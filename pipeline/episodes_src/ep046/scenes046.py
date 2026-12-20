# ---------------- Ep 046 scenes: the "Julia" sound (NOAA, 1 Mar 1999) - code-drawn sonar / spectrogram / chart / iceberg ----------------
WJ = json.load(open("words.json"))
def wt(i, k): return WJ[str(i)][k][0]
HL = set('microphones pacific voice 1999 noaa ocean every hydrophone array same sound 2 43 minutes seconds 16 rises falls calling julia whale submarine never seen ice alive comment one word thousands south antarctica giant iceberg aground scraping floor saw cameras only'.split())
REDW = {"voice", "calling", "alive", "cameras", "never"}
ORG = (255, 140, 40)
import soundfile as _sf
_j, _jsr = _sf.read("julia.wav")
JENV = env_from(np.abs(_j), _jsr)
def jenv(t):
    i = int((t % TOTAL) * FPS); return float(JENV[i]) if 0 <= i < len(JENV) else 0.0

def big(img, t, t0, text, x, y, size, col, t1=None, stroke=(0, 0, 0)):
    if t < t0 or (t1 is not None and t > t1): return
    k = 1.0 if t0 < 0 else eout((t - t0) / 0.15); sc = 1.4 - 0.4 * k
    f = font(FONT_BIG, size); b = f.getbbox(text); lay = Image.new("RGBA", (b[2] + 40, b[3] + 40), (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((20, 10), text, font=f, fill=col + (255,), stroke_width=8, stroke_fill=stroke + (235,))
    lay = lay.resize((max(1, int(lay.width * sc)), max(1, int(lay.height * sc))))
    lay.putalpha(lay.split()[3].point(lambda v: int(v * min(1, k * 1.4))))
    img.alpha_composite(lay, (int(x - lay.width / 2), int(y - lay.height / 2)))
def tg(img, t, t0, text, y=170, col=AMBER, x=96, size=36):
    if t < t0: return
    n = int(len(text) * min(1, (t - t0) / 0.45)); ImageDraw.Draw(img).text((x, y), text[:n], font=font(FONT_SMB, size), fill=col + (255,), stroke_width=3, stroke_fill=(0, 0, 0, 220))

# --- spectrogram: scrolling, harmonic "voice" bands, inferno-like palette ---
SY0, SY1 = 520, 1120
_sx = np.arange(W, dtype=np.float32); _sy = np.arange(SY1 - SY0, dtype=np.float32)[:, None]
_SN = rng.random((SY1 - SY0, 2112)).astype(np.float32)
def fcont(tau): return 0.30 + 0.16 * np.sin(tau * 1.05) + 0.06 * np.sin(tau * 3.3 + 1)
PAL = np.array([[2, 4, 14], [30, 10, 60], [140, 30, 70], [240, 110, 30], [255, 200, 90], [255, 250, 230]], np.float32)
def palette(v):
    v = np.clip(v, 0, 1) * (len(PAL) - 1); i = np.floor(v).astype(int); i = np.minimum(i, len(PAL) - 2); f = (v - i)[..., None]
    return PAL[i] * (1 - f) + PAL[i + 1] * f
def spectro(arr, t, speed=260, gain=1.0, live=None, zoom=1.0):
    tau = t - (W - _sx) / speed
    env = np.array([jenv(x) if live is None else live for x in tau[::8]], np.float32)
    env = np.repeat(env, 8)[:W]
    hgt = SY1 - SY0; f = fcont(tau) * hgt * 0.42 * zoom
    yb = hgt - 30 - _sy
    v = np.zeros((hgt, W), np.float32)
    for k, a in [(1, 1.0), (2, 0.7), (3, 0.5), (4, 0.33), (5, 0.2)]:
        v += a * np.exp(-((yb - k * f) / (9 + 3 * k)) ** 2)
    v *= (0.15 + 1.1 * env)[None, :] * gain
    sh = int(t * speed) % 1024
    v += 0.16 * _SN[:, sh:sh + W] * (0.6 + 0.4 * (yb / hgt))
    arr[SY0:SY1] = arr[SY0:SY1] * 0.25 + palette(v)
    edge = sharp_img(lambda d, s: d.rectangle((40, SY0 - 4, W - 40, SY1 + 4), outline=(90, 60, 40), width=3))
    arr[:] = np.maximum(arr, edge)

def bg_deep(arr, t, warm=0.0):
    arr[:] = grad((8, 26, 40), (0, 3, 8), 0.9)
    arr += RAYS[..., None] * np.array([40, 90, 110], np.float32) * 0.5
    if warm: arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse((140 * s, 500 * s, 940 * s, 1300 * s), fill=ORG), 200) * warm)
    snow(arr, t, 0.04)

def s_hook(t, arr, img, t0):
    arr[:] = grad((6, 8, 18), (0, 0, 4), 0.8); snow(arr, t, 0.03, bright=0.5)
    te = t - TOTAL if t > TOTAL - LOOPCUT else t
    spectro(arr, te, gain=1.3)
    return [lambda: big(img, t, -1, "A VOICE", 540, 250, 230, AMBER), lambda: big(img, t, -1, "UNDER THE SEA?", 540, 420, 130, WHITE),
            lambda: tg(img, t, -1, "SOUND RECREATED · BASED ON NOAA RECORDING", 1640, (200, 200, 190), 70, 30)]

def s_date(t, arr, img, t0):
    lt = t - t0
    arr[:] = grad((30, 40, 52), (4, 8, 14), 0.9)
    # storm surface line and mooring cable going down to a hydrophone
    yS = 520 - 40 * ease(lt / 3)
    def sea_(d, s):
        pts = [(x, yS + 18 * math.sin(x / 70 + lt * 2.2) + 8 * math.sin(x / 23 - lt * 3)) for x in range(0, W + 10, 10)]
        d.polygon(pts + [(W, H), (0, H)], fill=(10, 30, 44))
    m = sharp_img(sea_); arr[:] = np.where(m.sum(2, keepdims=True) > 0, m, arr)
    arr[:] = screen(arr, RAYS[..., None] * np.array([40, 90, 110], np.float32) * 0.5 * (yy > yS)[..., None])
    snow(arr, t, 0.04)
    bx = 540 + 10 * math.sin(lt * 1.5)
    def buoy(d, s):
        d.ellipse((bx - 40, yS - 30, bx + 40, yS + 20), fill=(200, 80, 30)); d.line([(bx, yS - 30), (bx, yS - 120)], fill=(160, 160, 160), width=5)
        d.line([(bx, yS + 20), (540, 1500)], fill=(120, 140, 150), width=4)
        d.rounded_rectangle((510, 1420, 570, 1560), radius=26, fill=(150, 170, 175))
    arr[:] = np.maximum(arr, sharp_img(buoy))
    blink = 0.5 + 0.5 * math.sin(lt * 7)
    arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse((bx - 14) * s, (yS - 134) * s, (bx + 14) * s, (yS - 106) * s) if False else d.ellipse(((bx - 14) * s, (yS - 134) * s, (bx + 14) * s, (yS - 106) * s), fill=ORG), 30) * (0.6 + blink))
    def rings(d, s):
        for k in range(3):
            r = (lt * 300 + k * 260) % 780; a = max(0, 1 - r / 780)
            d.ellipse(((540 - r) * s, (1490 - r * 0.35) * s, (540 + r) * s, (1490 + r * 0.35) * s), outline=tuple(int(c * a) for c in (90, 230, 255)), width=max(1, int(5 * s)))
    arr[:] = screen(arr, sharp_img(rings) * 0.8)
    return [lambda: big(img, t, t0 + 0.05, "1 MARCH 1999", 540, 250, 190, AMBER, t1=wt(1, 3) - 0.05),
            lambda: big(img, t, wt(1, 3), "NOAA IS LISTENING", 540, 250, 140, WHITE),
            lambda: tg(img, t, wt(1, 3), "HYDROPHONE · EQUATORIAL PACIFIC", 1600, CYAN)]

PHONES = [(220, 900), (400, 840), (560, 930), (720, 860), (880, 920), (320, 1060), (640, 1080), (820, 1040)]
def s_array(t, arr, img, t0):
    lt = t - t0; zoom = 1.15 - 0.2 * ease(lt / 4)
    chart_base(arr, t, zoom)
    hit = wt(2, 11)
    def eq(d, s): d.line([(0, 960), (W, 960)], fill=(90, 130, 160), width=3)
    arr[:] = np.maximum(arr, sharp_img(eq))
    for j, (x, y) in enumerate(PHONES):
        on = t > wt(2, 1) + j * 0.18
        col = (255, 120, 40) if (t > hit) else ((90, 230, 255) if on else (40, 70, 90))
        k = 1.6 if t > hit else 1.0
        arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(((x - 18) * s, (y - 18) * s, (x + 18) * s, (y + 18) * s), fill=col), 28) * k)
        arr[:] = screen(arr, sharp_img(lambda d, s: d.ellipse((x - 10, y - 10, x + 10, y + 10), fill=col)))
    if t > hit:
        lt2 = t - hit
        def rings(d, s):
            for k in range(4):
                r = ((lt2 * 500 + k * 220) % 1300); a = max(0, 1 - r / 1300)
                d.ellipse(((540 - r) * s, (2000 - r) * s, (540 + r) * s, (2000 + r) * s), outline=tuple(int(c * a) for c in ORG), width=max(1, int(6 * s)))
        arr[:] = screen(arr, sharp_img(rings))
    return [lambda: big(img, t, t0 + 0.05, "EVERY HYDROPHONE", 540, 250, 150, WHITE, t1=hit - 0.05),
            lambda: big(img, t, hit, "SAME SOUND", 540, 250, 200, ORG),
            lambda: tg(img, t, t0 + 0.2, "EQUATOR", 1000, (120, 170, 200), 60, 30)]

def s_timer(t, arr, img, t0):
    lt = t - t0
    arr[:] = grad((14, 10, 8), (0, 0, 0), 0.8); snow(arr, t, 0.02, bright=0.4)
    p = ease(lt / max(0.5, wt(3, 6) - t0)); sec = int(163 * p)
    pts = wave_path(W / 2, 1450, 960, 70 + 60 * math.sin(lt * 3), t * 2, 220)
    arr[:] = screen(arr, glow_img(lambda d, s: d.line([(x * s, y * s) for x, y in pts], fill=ORG, width=max(1, int(30 * s))), 26) * 0.8)
    def bar(d, s):
        d.rounded_rectangle((120, 1080, 960, 1110), radius=14, fill=(50, 40, 30)); d.rounded_rectangle((120, 1080, 120 + 840 * p, 1110), radius=14, fill=(255, 150, 50))
    arr[:] = np.maximum(arr, sharp_img(bar))
    return [lambda: big(img, t, -1, f"{sec // 60}:{sec % 60:02d}", 540, 760, 340, WHITE),
            lambda: big(img, t, wt(3, 2), "2 MIN 43 SEC", 540, 250, 170, AMBER)]

def s_slow(t, arr, img, t0):
    arr[:] = grad((6, 8, 18), (0, 0, 4), 0.8); snow(arr, t, 0.03, bright=0.5)
    spectro(arr, t, speed=330, gain=1.5, zoom=1.15)
    return [lambda: big(img, t, t0 + 0.05, "x16 SPEED", 540, 250, 200, CYAN, t1=wt(4, 5) - 0.05),
            lambda: big(img, t, wt(4, 5), "RISES…", 540, 250, 200, AMBER, t1=wt(4, 7) - 0.05),
            lambda: big(img, t, wt(4, 7), "…AND FALLS", 540, 250, 200, AMBER),
            lambda: tg(img, t, -1, "SOUND RECREATION", 1640, (200, 200, 190), 70, 30)]

def s_julia(t, arr, img, t0):
    lt = t - t0
    arr[:] = grad((18, 8, 4), (0, 0, 0), 0.7)
    pts = wave_path(W / 2, 1560, 980, 140 + 90 * math.sin(lt * 2.5), t * 1.6, 240)
    arr[:] = screen(arr, glow_img(lambda d, s: d.line([(x * s, y * s) for x, y in pts], fill=ORG, width=max(1, int(44 * s))), 36) * 1.1)
    arr[:] = screen(arr, sharp_img(lambda d, s: d.line(pts, fill=(255, 230, 190), width=6)))
    arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse((240 * s, 520 * s, 840 * s, 980 * s), fill=ORG), 160) * 0.4 * (1 + 0.1 * math.sin(lt * 9)))
    return [lambda: big(img, t, t0 + 0.05, "NICKNAMED", 540, 360, 120, WHITE),
            lambda: big(img, t, wt(5, 3), "\"JULIA\"", 540, 740, 300, AMBER)]

def s_theory(t, arr, img, t0):
    lt = t - t0
    bg_deep(arr, t)
    a1, a2 = wt(6, 2) - 0.1, wt(6, 4) - 0.1
    if t < a1:
        wh = sharp_img(lambda d, s: whale(d, s, 200 + lt * 160, 860, 880, lt, (255, 255, 255))); arr[:] = arr * (1 - wh / 255 * 0.85)
        out = [lambda: big(img, t, t0 + 0.05, "A WHALE?", 540, 300, 220, WHITE)]
    elif t < a2:
        l2 = t - a1; sub = sharp_img(lambda d, s: submarine(d, s, 900 - l2 * 220, 860, 780, (255, 255, 255))); arr[:] = arr * (1 - sub / 255 * 0.9)
        out = [lambda: big(img, t, a1, "A SUBMARINE?", 540, 300, 190, WHITE)]
    else:
        l3 = t - a2
        arr[:] = arr * 0.55
        arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(((540 - 90) * s, (880 - 60) * s, (540 + 90) * s, (880 + 60) * s), fill=ORG), 90) * (0.8 + 0.4 * math.sin(l3 * 6)))
        out = [lambda: big(img, t, a2, "SOMETHING", 540, 300, 200, RED), lambda: big(img, t, a2 + 0.25, "UNSEEN?", 540, 500, 200, RED)]
    return out

def s_question(t, arr, img, t0):
    lt = t - t0
    L_ = grad((20, 70, 100), (2, 10, 20), 1.0); R_ = grad((110, 50, 14), (14, 4, 0), 1.0)
    split = 540 + 14 * math.sin(lt * 3)
    arr[:] = np.where((xx < split)[..., None], L_, R_)
    snow(arr, t, 0.04)
    arr[:] = screen(arr, glow_img(lambda d, s: d.line([(split * s, 0), (split * s, H * s)], fill=(255, 255, 255), width=max(1, int(8 * s))), 20))
    return [lambda: big(img, t, wt(7, 0), "ICE", 280, 800, 230, CYAN), lambda: big(img, t, wt(7, 2), "ALIVE", 800, 800, 210, ORG),
            lambda: big(img, t, wt(7, 3), "COMMENT ONE WORD", 540, 300, 120, WHITE)]

def s_trace(t, arr, img, t0):
    lt = t - t0; zoom = 0.9 + 0.15 * ease(lt / 4)
    chart_base(arr, t, zoom)
    # Antarctica coast at bottom
    def ant(d, s):
        pts = [(x, 1560 + 50 * math.sin(x / 90) + 30 * math.sin(x / 31)) for x in range(0, W + 10, 10)]
        d.polygon(pts + [(W, H), (0, H)], fill=(225, 235, 240))
    m = sharp_img(ant); arr[:] = np.where(m.sum(2, keepdims=True) > 0, m * 0.85, arr)
    p = ease((t - wt(8, 1)) / 1.8)
    y = 420 + 1100 * p
    arr[:] = screen(arr, sharp_img(lambda d, s: d.line([(540, 420), (540 + 40 * math.sin(p * 3), y)], fill=ORG, width=8)))
    arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(((540 - 26) * s, (y - 26) * s, (540 + 26) * s, (y + 26) * s), fill=RED), 40) * 1.5)
    return [lambda: big(img, t, t0 + 0.05, "THOUSANDS OF MILES", 540, 250, 130, WHITE, t1=wt(8, 8) - 0.05),
            lambda: big(img, t, wt(8, 8), "ANTARCTICA", 540, 250, 190, CYAN),
            lambda: tg(img, t, t0 + 0.1, "EQUATORIAL ARRAY", 360, CYAN, 360, 32),
            lambda: tg(img, t, wt(8, 8), "EST. SOURCE: BRANSFIELD STRAIT – CAPE ADARE", 1440, (40, 40, 40), 80, 30)]

ICE = [(-420, 0), (-300, 160), (-120, 260), (60, 230), (260, 300), (430, 120), (470, -40), (300, -30), (0, 10), (-260, -20)]
def s_iceberg(t, arr, img, t0):
    lt = t - t0
    arr[:] = grad((20, 60, 80), (2, 8, 14), 1.0)
    arr += RAYS[..., None] * np.array([60, 120, 140], np.float32) * 0.6
    ground = wt(9, 6)
    cx = 520 - 140 * ease(lt / 4); cy = 760 + (60 * ease((t - wt(9, 5)) / 0.8) if t > wt(9, 5) else 0)
    sk = 6 * math.sin(t * 40) if 0 <= t - ground < 0.6 else 0
    def berg(d, s, c):
        d.polygon([((cx + sk + x * 1.4) * s, (cy + y * 1.6) * s) for x, y in ICE], fill=c)
    arr[:] = screen(arr, glow_img(lambda d, s: berg(d, s, (120, 200, 230)), 50) * 0.7)
    b = sharp_img(lambda d, s: berg(d, s, (255, 255, 255))) / 255
    shade = np.clip(0.55 + 0.45 * (1 - (yy - 600) / 700), 0.3, 1)[..., None]
    arr[:] = arr * (1 - b) + b * np.array([170, 215, 230], np.float32) * shade
    def bed(d, s): d.polygon([(0, 1330), (300, 1300), (700, 1320), (1080, 1290), (1080, 1920), (0, 1920)], fill=(255, 255, 255))
    bm = sharp_img(bed) / 255; arr[:] = arr * (1 - bm) + bm * np.array([26, 30, 34], np.float32)
    if t > ground:
        l2 = t - ground
        def dust(d, s):
            for k in range(50):
                ph = (l2 * 0.5 + k * 0.071) % 1; x = 200 + (k * 97) % 700 + ph * 140 * math.sin(k); y = 1300 - ph * 300 * (0.4 + (k % 5) / 5)
                r = 6 + 30 * ph; c = int(90 * (1 - ph))
                d.ellipse(((x - r) * s, (y - r) * s, (x + r) * s, (y + r) * s), fill=(c, c, c))
        arr[:] = screen(arr, glow_img(dust, 14, 2))
    snow(arr, t, 0.05)
    return [lambda: big(img, t, t0 + 0.05, "GIANT ICEBERG", 540, 250, 190, CYAN, t1=ground - 0.05),
            lambda: big(img, t, ground, "RUN AGROUND", 540, 250, 200, WHITE),
            lambda: tg(img, t, t0 + 0.1, "NOAA'S MOST LIKELY SOURCE · RECREATION", 1650, AMBER, 96, 30)]

LOOPCUT = 1.6
def s_loop(t, arr, img, t0):
    u = t - TOTAL
    if t < TOTAL - LOOPCUT:
        lt = t - t0
        bg_deep(arr, t)
        sx = 540 + 300 * math.sin(lt * 0.9); sy = 900 + 100 * math.sin(lt * 1.3)
        dark = (np.clip(1 - np.hypot(xx - sx, yy - sy) / 320, 0, 1) ** 1.5)[..., None]
        arr[:] = arr * (0.3 + 2.4 * dark)
        return [lambda: big(img, t, t0 + 0.05, "NO ONE SAW IT", 540, 300, 180, WHITE, t1=wt(10, 6) - 0.05),
                lambda: big(img, t, wt(10, 6), "NO CAMERAS", 540, 300, 200, RED, t1=wt(10, 8) - 0.05),
                lambda: big(img, t, wt(10, 8), "ONLY…", 540, 300, 220, AMBER)]
    out = s_hook(t, arr, img, u); a = 1 - ease((t - (TOTAL - 0.35)) / 0.3)
    def endtxt():
        if t < TOTAL - 2.15: return
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); k = eout((t - TOTAL + 2.15) / 0.3)
        def c(y, s, f, col):
            b = d.textbbox((0, 0), s, font=f); d.text(((W - (b[2] - b[0])) // 2, y), s, font=f, fill=col + (int(255 * k),), stroke_width=6, stroke_fill=(0, 0, 0, int(220 * k)))
        d.rounded_rectangle((40, 1560, 1040, 1830), radius=30, fill=(0, 0, 0, int(190 * k)))
        d.rectangle((530, 1600, 550, 1640), fill=(230, 215, 190, int(255 * k))); d.ellipse((533, 1576, 547, 1600), fill=(255, 190, 90, int(255 * k)))
        c(1650, "FOLLOW", font(FONT_BIG, 90), AMBER)
        c(1760, "NEW DECLASSIFIED CASE EVERY DAY", font(FONT_SMB, 42), WHITE)
        lay.putalpha(lay.split()[3].point(lambda v: int(v * a))); img.alpha_composite(lay)
    return out + [endtxt]

_F = [lambda t, a, i: s_hook(t, a, i, t), s_date, s_array, s_timer, s_slow, s_julia, s_theory, s_question, s_trace, s_iceberg, s_loop]
_B = [0.0] + [ps(i) - 0.12 for i in range(1, len(_F))] + [TOTAL]
SC = [(_B[j], _B[j + 1], (_F[0] if j == 0 else (lambda f, t0: (lambda t, a, i: f(t, a, i, t0)))(_F[j], _B[j]))) for j in range(len(_F))]
IMPACTS = [wt(0, 12), wt(2, 11), wt(3, 5), wt(5, 3), wt(7, 0), wt(9, 6)]
