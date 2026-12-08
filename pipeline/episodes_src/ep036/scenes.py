# ---------------- Ep 036 scenes: the oarfish "doomsday fish" - "abyss + seismograph" style: navy-black deep water, silver ribbon fish with red crest, red quake traces, Japanese wave motifs ----------------
WJ = json.load(open("words.json"))
def wt(i, k): return WJ[str(i)][k][0]
HL = set("silver sea serpent 5 metres beach panic oarfish doomsday fish dark hundreds japan legend messenger palace god rises earthquake 2011 tsunami claimed washing ashore omen coincidence comment one word scientists 80 years sightings just match this year surfacing mexico philippines chile every time same way".split())
REDW = {"panic", "doomsday", "earthquake", "tsunami", "omen"}
NAVY0 = (2, 6, 16); NAVY1 = (8, 24, 46); SIL = (4, 6, 10); SILVER = (200, 210, 225); CREST = (230, 40, 40)
def PP(pts, s):
    if isinstance(pts[0], (int, float, np.floating)): return [v * s for v in pts]
    return [(x * s, y * s) for x, y in pts]
def paint(arr, fn, col, a=1.0):
    m = sharp_img(lambda d, s: fn(d, s, (255, 255, 255)))[..., :1] / 255 * a
    arr[:] = arr * (1 - m) + m * np.array(col, np.float32)
_r = np.random.default_rng(36)
PART = [(_r.uniform(0, W), _r.uniform(0, H), _r.uniform(2, 6)) for _ in range(90)]
def motes(arr, t, vy=-30, col=(120, 200, 255), a=0.6):
    def f(d, s, c):
        for x, y, r in PART:
            yy_ = (y + vy * t) % H; d.ellipse(PP((x - r, yy_ - r, x + r, yy_ + r), s), fill=c)
    arr[:] = screen(arr, glow_img(lambda d, s: f(d, s, col), 8) * a)
def deep(arr, t, k=1.0):
    arr[:] = grad(tuple(c * k for c in NAVY1), tuple(c * k for c in NAVY0), 1.0)
    arr[:] = screen(arr, glow_img(lambda d, s: [d.polygon(PP([(x + 40 * math.sin(t * 0.5 + x), -10), (x + 90, -10), (x + 300, 1920), (x + 160, 1920)], s), fill=(30, 60, 90)) for x in (120, 480, 800)], 70) * 0.6 * k)
def path(x0, y0, x1, y1, amp, ph, n=60, waves=2.0):
    pts = []
    for j in range(n + 1):
        u = j / n; x = x0 + (x1 - x0) * u; y = y0 + (y1 - y0) * u
        dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy) + 1e-6; nx, ny = -dy / L, dx / L
        o = amp * math.sin(2 * math.pi * waves * u - ph) * (0.3 + 0.7 * u)
        pts.append((x + nx * o, y + ny * o))
    return pts
def oarfish(arr, pts, R=46, glow=0.0, col=SILVER):
    n = len(pts) - 1; up = []; dn = []; rr = []
    for j in range(n + 1):
        a = pts[max(0, j - 1)]; b = pts[min(n, j + 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) + 1e-6; nx, ny = -dy / L, dx / L
        r = R * (1 - j / n) ** 0.7 + 3 if j > 2 else R * (0.7 + 0.1 * j); rr.append((nx, ny, r))
        up.append((pts[j][0] + nx * r, pts[j][1] + ny * r)); dn.append((pts[j][0] - nx * r, pts[j][1] - ny * r))
    if glow > 0: arr[:] = screen(arr, glow_img(lambda d, s: d.polygon(PP(up + dn[::-1], s), fill=(120, 170, 220)), 40) * glow)
    def fin(d, s, c):
        for j in range(2, n, 1):
            nx, ny, r = rr[j]; x, y = up[j]; d.line(PP([(x, y), (x + nx * 24, y + ny * 24)], s), fill=c, width=max(1, int(7 * s)))
        x, y = up[1]; nx, ny, _ = rr[1]
        for k in range(6): d.line(PP([(x, y), (x + nx * (90 + 25 * k) - (k - 2) * 22, y + ny * (90 + 25 * k) + k * 8)], s), fill=c, width=max(1, int(8 * s)))
    paint(arr, fin, CREST)
    paint(arr, lambda d, s, c: d.polygon(PP(up + dn[::-1], s), fill=c), col)
    paint(arr, lambda d, s, c: d.line(PP([((u[0] + p[0]) / 2, (u[1] + p[1]) / 2) for u, p in zip(up, pts)], s), fill=c, width=max(1, int(6 * s))), (240, 245, 255), 0.6)
    paint(arr, lambda d, s, c: d.line(PP([((q[0] + p[0]) / 2, (q[1] + p[1]) / 2) for q, p in zip(dn, pts)], s), fill=c, width=max(1, int(5 * s))), (120, 130, 150), 0.7)
    hx, hy = pts[1]; paint(arr, lambda d, s, c: d.ellipse(PP((hx - 11, hy - 11, hx + 11, hy + 11), s), fill=c), (10, 10, 14))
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
def hud(img, t, depth=None):
    d = ImageDraw.Draw(img); f = font(FONT_SMB, 32)
    if int(t * 2) % 2 == 0: d.ellipse((92, 112, 116, 136), fill=RED + (255,))
    d.text((130, 106), "CASE FILE · THE DOOMSDAY FISH · RECREATION", font=f, fill=WHITE + (230,), stroke_width=3, stroke_fill=(0, 0, 0, 200))
    if depth is not None:
        d.rounded_rectangle((760, 160, 990, 230), radius=12, fill=(0, 0, 0, 170)); d.text((780, 168), f"-{depth:04d} M", font=font(FONT_BIG, 50), fill=CYAN + (255,))
def tg(img, t, t0, text, y=170, col=AMBER):
    if t < t0: return
    n = int(len(text) * min(1, (t - t0) / 0.45)); ImageDraw.Draw(img).text((96, y), text[:n], font=font(FONT_SMB, 36), fill=col + (255,), stroke_width=3, stroke_fill=(0, 0, 0, 220))
def quake_line(arr, t, y0, amp, col=(255, 60, 60), a=1.0):
    pts = [(x, y0 + amp * math.sin(x * 0.11 + t * 30) * math.sin(x * 0.013 + t * 3) * (0.4 + 0.6 * abs(math.sin(x * 0.031 - t * 7)))) for x in range(0, W + 10, 8)]
    arr[:] = screen(arr, glow_img(lambda d, s: d.line(PP(pts, s), fill=col, width=int(8 * s) + 1), 16) * a)
    paint(arr, lambda d, s, c: d.line(PP(pts, s), fill=c, width=max(1, int(4 * s))), (255, 200, 200), a)
def people(d, s, x, y, sc, c):
    def P(px, py): return ((x + px * sc) * s, (y + py * sc) * s)
    d.ellipse([*P(-38, -520), *P(38, -440)], fill=c); d.polygon([P(-55, -440), P(55, -440), P(65, -200), P(-65, -200)], fill=c)
    for k in (-1, 1): d.polygon([P(k * 22 - 15, -210), P(k * 22 + 15, -210), P(k * 26 + 15, 0), P(k * 26 - 15, 0)], fill=c)

# ---------------- hook / loop target ----------------
CUT1 = ps(1) - 0.1
def beach(arr, t, u):
    arr[:] = grad((14, 22, 44), (70, 60, 80), 1.0)
    arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(PP((640, 380, 860, 600), s), fill=(255, 170, 110)), 80) * 0.5)
    paint(arr, lambda d, s, c: d.rectangle(PP((0, 760, W, 1100), s), fill=c), (20, 36, 60))
    for j in range(5):
        y = 900 + j * 50 + 20 * math.sin(t * 1.2 + j)
        paint(arr, lambda d, s, c, y=y: d.line(PP([(x, y + 8 * math.sin(x * 0.02 + t * 2 + j)) for x in range(0, W + 20, 20)], s), fill=c, width=max(1, int(4 * s))), (150, 170, 190), 0.5)
    paint(arr, lambda d, s, c: d.rectangle(PP((0, 1100, W, H), s), fill=c), (56, 50, 52))
    fy = 1110 + 25 * math.sin(t * 0.9); paint(arr, lambda d, s, c: d.polygon(PP([(0, 1100), (W, 1100), (W, fy + 40), (0, fy + 70)], s), fill=c), (200, 210, 220), 0.35)
def shot_beach(t, arr, u):
    beach(arr, t, u)
    oarfish(arr, path(980, 1260, 80, 1700, 55, 0.4 + 0.05 * math.sin(t * 2), 70, 2.2), 58, 0.35)
def s_hook(t, arr, img, u):
    if u < CUT1: shot_beach(u, arr, u)
    else:
        shot_beach(u, arr, u)
        for j, (x, sc) in enumerate(((140, 1.25), (330, 1.1), (760, 1.15), (950, 1.3))): paint(arr, lambda d, s, c, x=x, sc=sc: people(d, s, x + 10 * math.sin(t * 3 + j), 1900, sc, c), SIL)
    fin_(arr, t)
    out = [lambda: hud(img, t)]
    if 0 <= u < CUT1:
        out.append(lambda: big(img, t, wt(0, 4), "5 METRES", 540, 360, 200, WHITE))
    elif u >= CUT1: out.append(lambda: big(img, t, wt(1, 4), "PANIC", 540, 380, 240, RED))
    return out

def s_name(t, arr, img, t0):
    lt = t - t0; deep(arr, t); motes(arr, t)
    oarfish(arr, path(560 + 60 * math.sin(lt), 300 - 60 * lt, 520, 2000, 90, lt * 4, 70, 2.5), 50, 0.6)
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(2, 3), "OARFISH", 540, 520, 220, WHITE, t1=wt(2, 8) - 0.1), lambda: big(img, t, wt(2, 8), "DOOMSDAY FISH", 540, 520, 150, RED)]

def s_deep(t, arr, img, t0):
    lt = t - t0; deep(arr, t, max(0.25, 1 - lt / 3)); motes(arr, t, -120, (90, 160, 220), 0.5)
    oarfish(arr, path(300, 900 + 30 * math.sin(lt * 2), 1080, 1250, 70, lt * 5, 60, 2), 40, 0.9)
    fin_(arr, t)
    dp = int(200 + 800 * ease(lt / 2.8))
    return [lambda: hud(img, t, dp), lambda: big(img, t, wt(3, 4), "IN THE DARK", 540, 1600, 170, CYAN)]

def s_legend(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((24, 20, 30), (8, 12, 26))
    arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(PP((240, 300, 840, 900), s), fill=(200, 40, 40)), 30) * 0.9)
    def waves(d, s, c):
        for row in range(7):
            for col_ in range(-1, 9):
                cx = col_ * 150 + (75 if row % 2 else 0) + 20 * math.sin(t); cy = 1300 + row * 90
                for rr_ in (70, 48, 26): d.arc(PP((cx - rr_, cy - rr_, cx + rr_, cy + rr_), s), 180, 360, fill=c, width=max(1, int(6 * s)))
    paint(arr, lambda d, s, c: d.rectangle(PP((0, 1240, W, H), s), fill=c), (10, 20, 44)); paint(arr, waves, (90, 140, 200))
    oarfish(arr, path(-100, 1100 - 40 * lt, 1200, 760 - 40 * lt, 60, lt * 3, 70, 1.5), 44, 0.4)
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: tg(img, t, t0 + 0.1, "JAPANESE NAME: RYUGU NO TSUKAI"), lambda: big(img, t, wt(4, 7), "MESSENGER", 540, 330, 160, WHITE, t1=wt(4, 10) - 0.1), lambda: big(img, t, wt(4, 10), "OF THE SEA GOD", 540, 330, 140, AMBER)]

def s_quake(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((20, 10, 12), (6, 4, 8))
    ts = wt(5, 4); k = min(1, max(0, (t - ts) / 0.3)) if t > ts else 0.08
    quake_line(arr, t, 1000, 40 + 260 * k)
    if t > ts:
        cr = [(540, 1300)]; r = np.random.default_rng(5)
        for j in range(14): cr.append((cr[-1][0] + r.uniform(-90, 90), cr[-1][1] + 45))
        paint(arr, lambda d, s, c: d.line(PP(cr, s), fill=c, width=max(1, int(10 * s))), (255, 120, 60), min(1, (t - ts) / 0.4))
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(5, 0), "WHEN IT RISES", 540, 520, 150, WHITE, t1=ts - 0.1), lambda: big(img, t, ts, "EARTHQUAKE", 540, 520, 190, RED)]

COAST = [(700 + 120 * math.sin(j * 0.5) + 40 * math.sin(j * 1.9), 380 + j * 60) for j in range(24)]
def s_2011(t, arr, img, t0):
    lt = t - t0; deep(arr, t, 0.7)
    paint(arr, lambda d, s, c: d.polygon(PP(COAST + [(W + 20, H), (W + 20, 380)], s), fill=c), (40, 44, 50))
    paint(arr, lambda d, s, c: d.line(PP(COAST, s), fill=c, width=max(1, int(5 * s))), (180, 190, 200))
    nshow = int(14 * ease(lt / 3.0))
    for j in range(nshow):
        x, y = COAST[3 + j]; paint(arr, lambda d, s, c, x=x, y=y: d.line(PP([(x - 120, y - 10), (x - 20, y + 10)], s), fill=c, width=max(1, int(9 * s))), SILVER)
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(6, 2), "2011", 300, 640, 230, AMBER), lambda: tg(img, t, wt(6, 6), "CLAIMED · NOT PROVEN", 260, RED)]

def s_question(t, arr, img, t0):
    lt = t - t0; deep(arr, t, 0.6); motes(arr, t)
    arr[:, :W // 2] *= np.array([1.4, 0.6, 0.6], np.float32)
    oarfish(arr, path(540 + 30 * math.sin(lt * 2), 500, 540, 1900, 70, lt * 4, 70, 2), 50, 0.6)
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(7, 0), "OMEN", 540, 330, 190, RED), lambda: big(img, t, wt(7, 2), "COINCIDENCE?", 540, 540, 150, AMBER),
            lambda: big(img, t, wt(7, 3), "COMMENT ONE WORD", 540, 1760, 100, AMBER)]

_rd = np.random.default_rng(11); DOTS = [(_rd.uniform(110, 970), _rd.uniform(560, 1500)) for _ in range(336)]
def s_study(t, arr, img, t0, match=False):
    lt = t - t0; arr[:] = grad((10, 14, 22), (4, 6, 12))
    nshow = 336 if match else int(336 * ease(lt / 2.6)); fade = ease((t - wt(9, 3)) / 0.6) if match and t > wt(9, 3) else 0
    paint(arr, lambda d, s, c: [d.ellipse(PP((x - 7, y - 7, x + 7, y + 7), s), fill=c) for x, y in DOTS[:nshow]], (120, 140, 160), 1 - 0.8 * fade)
    if match:
        x, y = DOTS[170]; arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(PP((x - 30, y - 30, x + 30, y + 30), s), fill=AMBER), 20) * fade)
        paint(arr, lambda d, s, c: d.ellipse(PP((x - 14, y - 14, x + 14, y + 14), s), fill=c), AMBER, fade)
    paint(arr, lambda d, s, c: d.line(PP([(110, 1600), (970, 1600)], s), fill=c, width=max(1, int(4 * s))), (160, 170, 180))
    fin_(arr, t)
    if match: return [lambda: hud(img, t), lambda: big(img, t, wt(9, 3), "1 MATCH", 540, 380, 230, AMBER), lambda: tg(img, t, t0 + 0.05, "STUDY · 2019 · 336 SIGHTINGS", 1640, WHITE)]
    return [lambda: hud(img, t), lambda: tg(img, t, t0 + 0.1, "1928 ———————————— 2011", 1640, WHITE), lambda: big(img, t, wt(8, 3), "80+ YEARS", 540, 380, 200, WHITE)]
def s_match(t, arr, img, t0): return s_study(t, arr, img, t0, True)

PINS = [("MEXICO", 300, 760, 10, 6), ("PHILIPPINES", 760, 1040, 10, 8), ("CHILE", 380, 1360, 10, 9)]
def s_now(t, arr, img, t0):
    lt = t - t0; deep(arr, t, 0.8); motes(arr, t, -20)
    oarfish(arr, path(-150, 1700, 1250, 1500 - 60 * lt, 60, lt * 4, 70, 2), 40, 0.5)
    out = [lambda: hud(img, t), lambda: big(img, t, wt(10, 1), "2026", 540, 420, 200, AMBER, t1=wt(10, 6) - 0.1)]
    for name, x, y, _, k in PINS:
        if t > wt(10, k):
            arr[:] = screen(arr, glow_img(lambda d, s, x=x, y=y: d.ellipse(PP((x - 30, y - 30, x + 30, y + 30), s), fill=RED), 16))
            out.append(lambda name=name, x=x, y=y, k=k: big(img, t, wt(10, k), name, x + (40 if x < 540 else -40), y - 90, 110, WHITE))
    fin_(arr, t)
    return out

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
_B = [0.0, ps(2) - 0.15, ps(3) - 0.1, ps(4) - 0.1, ps(5) - 0.1, ps(6) - 0.15, ps(7) - 0.1, ps(8) - 0.1, ps(9) - 0.1, ps(10) - 0.15, LOOP0, TOTAL]
_F = [lambda t, a, i: s_hook(t, a, i, t), s_name, s_deep, s_legend, s_quake, s_2011, s_question, s_study, s_match, s_now, s_loop]
SC = [(_B[j], _B[j + 1], (_F[0] if j == 0 else (lambda f, t0: (lambda t, a, i: f(t, a, i, t0)))(_F[j], _B[j]))) for j in range(len(_F))]
IMPACTS = [wt(1, 4), wt(2, 8), wt(5, 4), wt(7, 2), wt(9, 3), wt(10, 6)]
