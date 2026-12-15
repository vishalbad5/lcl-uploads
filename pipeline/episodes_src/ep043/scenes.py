# ---------------- Ep 043 scenes: the golden orb - Blender (Cycles) plates from plates.py + moving light, marine snow, ROV HUD ----------------
WJ = json.load(open("words.json"))
def wt(i, k): return WJ[str(i)][k][0]
HL = set("golden egg filmed 2 miles 4 inches smooth rock hole something in out alaska 2023 robot live horror movie sucked touched comment one word yes no dna name 2026 answer never dead tissue anemonelike animal tentacles 7 feet nobody knows left behind".split())
REDW = {"hole", "horror", "nobody", "dead", "never"}
ORG = (255, 140, 40); GRN = (90, 255, 140)
def PP(pts, s):
    if isinstance(pts[0], (int, float, np.floating)): return [v * s for v in pts]
    return [(x * s, y * s) for x, y in pts]
def BB(a, b): return (min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1]))
def glow(arr, fn, col, blur=40, k=1.0):
    g = glow_img(lambda d, s: fn(d, s, (255, 255, 255)), blur)[..., :1] / 255
    arr[:] = screen(arr, g * np.array(col, np.float32) * k)
def big(img, t, t0, text, x, y, size, col, t1=None, stroke=(0, 0, 0)):
    if t < t0 or (t1 is not None and t > t1): return
    k = 1.0 if t0 < 0 else eout((t - t0) / 0.15); sc = 1.4 - 0.4 * k
    f = font(FONT_BIG, size); b = f.getbbox(text); lay = Image.new("RGBA", (b[2] + 40, b[3] + 40), (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((20, 10), text, font=f, fill=col + (255,), stroke_width=8, stroke_fill=stroke + (235,))
    lay = lay.resize((int(lay.width * sc), int(lay.height * sc)))
    lay.putalpha(lay.split()[3].point(lambda v: int(v * min(1, k * 1.4))))
    img.alpha_composite(lay, (int(x - lay.width / 2), int(y - lay.height / 2)))
def tg(img, t, t0, text, y=170, col=AMBER):
    if t < t0: return
    n = int(len(text) * min(1, (t - t0) / 0.45)); ImageDraw.Draw(img).text((96, y), text[:n], font=font(FONT_SMB, 36), fill=col + (255,), stroke_width=3, stroke_fill=(0, 0, 0, 220))



_pl = {}
def plate(n):
    if n not in _pl:
        im = Image.open(f"pl_{n}.png").convert("RGB"); _pl[n] = im
    return _pl[n]
def crop(n, z, cx, cy, t):
    """z = zoom, cx/cy = centre (0-1) of the plate; slow underwater sway added"""
    im = plate(n); w, h = im.size; z = max(1.0, z)
    cx += 0.004 * math.sin(t * 0.9); cy += 0.003 * math.sin(t * 1.23 + 1)
    cw, ch = w / z, h / z; x = min(max(cx * w - cw / 2, 0), w - cw); y = min(max(cy * h - ch / 2, 0), h - ch)
    return np.asarray(im.resize((W, H), Image.BICUBIC, box=(x, y, x + cw, y + ch)), np.float32)
def two(a, b, z, cx, cy, t, k):  # blend two light set-ups = a lamp that moves
    A = crop(a, z, cx, cy, t) / 255; B = crop(b, z, cx, cy, t) / 255
    return 255 * np.clip((1.15 * (1 - k) * A ** 2.2 + 1.15 * k * B ** 2.2), 0, 1) ** (1 / 2.2)
def lamp(t): return 0.5 + 0.5 * math.sin(t * 2 * math.pi / 4.0 - 0.9)
def sea(arr, t, b=0.45):
    snow(arr, t, speed=0.10, drift=(0.06, 0.02), bright=b, color=(200, 220, 225))
    arr *= 1 + 0.02 * math.sin(t * 31) + 0.015 * math.sin(t * 13)
def lerp(a, b, k): return a + (b - a) * k
def hud(img, t, rov=True):
    d = ImageDraw.Draw(img); f = font(FONT_SMB, 32)
    if int(t * 2) % 2 == 0: d.ellipse((92, 112, 116, 136), fill=RED + (255,))
    d.text((130, 106), "RECREATION · GULF OF ALASKA" if rov else "RECREATION · LAB", font=f, fill=WHITE + (230,), stroke_width=3, stroke_fill=(0, 0, 0, 200))
    if rov:
        for (x, y), (dx, dy) in zip(((70, 230), (1010, 230), (70, 1690), (1010, 1690)), ((1, 1), (-1, 1), (1, -1), (-1, -1))):
            d.line((x, y, x + 60 * dx, y), fill=WHITE + (130,), width=4); d.line((x, y, x, y + 60 * dy), fill=WHITE + (130,), width=4)
        d.text((92, 1630), "DEPTH ~3,300 M", font=f, fill=CYAN + (220,), stroke_width=3, stroke_fill=(0, 0, 0, 200))

def hook_bg(arr, t, u):
    z = 1.32 + 0.035 * u if u < 1.75 else 1.85 + 0.06 * (u - 1.75)
    cx, cy = (0.5, 0.50) if u < 1.75 else (0.56, 0.55)
    arr[:] = two("heroa", "herob", z, cx, cy, u, lamp(u)); sea(arr, u + 10)
def s_hook(t, arr, img, u):
    hook_bg(arr, t, u)
    return [lambda: hud(img, u + 10), lambda: big(img, t, -1, "GOLDEN EGG", 540, 330, 215, AMBER), lambda: big(img, t, -1, "2 MILES DOWN", 540, 540, 150, WHITE)]
def s_size(t, arr, img, t0):
    lt = t - t0; c2 = t >= wt(1, 4) - 0.05
    if not c2: arr[:] = crop("top", 1.12 + 0.07 * lt, 0.5, 0.5, t)
    else: arr[:] = crop("wide", 1.9 - 0.12 * (t - wt(1, 4)), 0.5, 0.62, t)
    sea(arr, t)
    def rule():
        if c2: return
        k = eout(lt / 0.4); d = ImageDraw.Draw(img); x0, x1 = 540 - 420 * k, 540 + 420 * k; y = 1480
        for w_, c in ((16, (0, 0, 0, 200)), (8, AMBER + (255,))):
            d.line((x0, y, x1, y), fill=c, width=w_); d.line((x0, y - 40, x0, y + 40), fill=c, width=w_); d.line((x1, y - 40, x1, y + 40), fill=c, width=w_)
    return [lambda: hud(img, t), rule, lambda: big(img, t, wt(1, 0), "4 INCHES", 540, 370, 220, WHITE, t1=wt(1, 4) - 0.05), lambda: big(img, t, wt(1, 4), "STUCK TO A ROCK", 540, 370, 150, AMBER)]
def s_hole(t, arr, img, t0):
    lt = t - t0; hit = t >= wt(2, 5) - 0.05
    if not hit: arr[:] = two("heroa", "herob", 1.5 + 0.25 * lt, 0.60, 0.53, t, 0.35)
    else: arr[:] = two("maca", "macb", 1.02 + 0.12 * (t - wt(2, 5)), 0.5, 0.5, t, 0.2 + 0.25 * (t - wt(2, 5)))
    sea(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(2, 5), "A HOLE", 540, 370, 240, RED)]
def s_inout(t, arr, img, t0):
    o = t >= wt(3, 4) - 0.05; l2 = t - wt(3, 4)
    if not o: arr[:] = two("maca", "macb", 1.35 + 0.35 * (t - t0), 0.52, 0.47, t, 0.75)
    else: arr[:] = two("maca", "macb", 2.5 - 0.6 * max(l2, 0), 0.55, 0.45, t, 0.15) * np.array([1.05, 0.8, 0.7], np.float32)
    sea(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(3, 2), "GOT IN?", 540, 370, 230, WHITE, t1=wt(3, 4) - 0.05), lambda: big(img, t, wt(3, 4), "GOT OUT?", 540, 370, 230, RED)]
def s_robot(t, arr, img, t0):
    lt = t - t0; c2 = t >= wt(4, 4) - 0.05; l2 = t - wt(4, 4)
    if not c2: arr[:] = crop("wide", 1.0 + 0.07 * lt, 0.5, 0.6, t)
    elif l2 < 1.5: arr[:] = crop("rov", 1.05 + 0.06 * l2, 0.5, 0.45, t)
    else: arr[:] = crop("rov", 1.7 + 0.08 * l2, 0.5, 0.34, t)
    if c2: glow(arr, lambda d, s, c: d.ellipse(PP((240, 420, 840, 900), s), fill=c), (255, 235, 190), 160, 0.10 + 0.03 * math.sin(t * 9))
    sea(arr, t, 0.7)
    return [lambda: hud(img, t), lambda: big(img, t, wt(4, 2), "ALASKA 2023", 540, 370, 190, AMBER, t1=wt(4, 4) - 0.05), lambda: big(img, t, wt(4, 9), "LIVE", 900, 320, 120, RED)]
def s_horror(t, arr, img, t0):
    lt = t - t0; c2 = t >= wt(5, 3) - 0.05
    if not c2: arr[:] = two("heroa", "herob", 1.25 + 0.05 * lt, 0.5, 0.5, t, 0.9)
    else: arr[:] = two("heroa", "herob", 1.7 + 0.14 * (t - wt(5, 3)), 0.58, 0.52, t, 0.6) * (0.35 if int(t * 11) % 7 == 0 else 1.0)
    arr *= np.array([1.2, 0.7, 0.62], np.float32); sea(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(5, 8), "HORROR MOVIE", 540, 370, 172, RED), lambda: tg(img, t, wt(5, 3), "SAID DURING THE 2023 DIVE", 480, WHITE)]
def s_suck(t, arr, img, t0):
    lt = t - t0; hit = t - wt(6, 3); sh = 0.006 * math.sin(t * 70) if hit > 0 else 0
    z = 1.05 + 0.05 * lt if hit < 0 else 1.45 + 0.25 * hit
    arr[:] = crop("suck", z, 0.5 + sh, 0.5 + sh * 0.6, t)
    if hit > 0:
        rr = np.random.default_rng(4); pr = [(rr.uniform(0, 6.28), rr.uniform(0, 1), rr.uniform(0.7, 1.4)) for _ in range(46)]
        def st(d, s, c):
            for a_, p_, v_ in pr:
                q = (p_ + hit * v_) % 1; R = 620 * (1 - q); x = 520 + R * math.cos(a_) * 0.9; y = 900 + R * math.sin(a_) * 0.8 - 160 * q
                d.line(PP([(x, y), (x + 0.07 * R * math.cos(a_), y + 0.07 * R * math.sin(a_))], s), fill=c, width=max(1, int(5 * s)))
        glow(arr, st, (210, 220, 225), 5, 0.6)
    sea(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(6, 3), "SUCKED UP", 540, 370, 200, AMBER)]
def s_question(t, arr, img, t0):
    lt = t - t0; c2 = t >= wt(7, 5) - 0.05
    arr[:] = two("heroa", "herob", (1.2 + 0.05 * lt) if not c2 else 1.5 + 0.04 * lt, 0.5, 0.5, t, 0.5)
    if c2: arr[:, :W // 2] *= np.array([0.55, 1.0, 0.7], np.float32); arr[:, W // 2:] *= np.array([1.15, 0.5, 0.45], np.float32)
    sea(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(7, 3), "TOUCH IT?", 540, 340, 220, WHITE), lambda: big(img, t, wt(7, 8), "YES", 270, 620, 210, GRN), lambda: big(img, t, wt(7, 10), "NO", 810, 620, 210, RED),
            lambda: big(img, t, wt(7, 5), "COMMENT ONE WORD", 540, 1500, 115, AMBER)]
def helix(arr, t, k=1.0, x0=870):
    def dr(d, s, c):
        for j in range(44):
            y = 480 + j * 24; a_ = j * 0.33 + t * 2.2; x1, x2 = x0 + 95 * math.sin(a_), x0 - 95 * math.sin(a_); r1 = 8 + 4 * math.cos(a_)
            if j % 2 == 0: d.line(PP([(x1, y), (x2, y)], s), fill=tuple(v // 3 for v in c), width=max(1, int(4 * s)))
            d.ellipse(PP((x1 - r1, y - r1, x1 + r1, y + r1), s), fill=c); d.ellipse(PP((x2 - 8, y - 8, x2 + 8, y + 8), s), fill=tuple(v // 2 for v in c))
    g = glow_img(lambda d, s: dr(d, s, (255, 255, 255)), 14)[..., :1] / 255; h_ = sharp_img(lambda d, s: dr(d, s, (255, 255, 255)))[..., :1] / 255
    arr[:] = screen(arr, (g * 0.8 + h_ * 0.9) * np.array(CYAN, np.float32) * k)
def s_dna(t, arr, img, t0):
    lt = t - t0; c2 = t >= wt(8, 4) - 0.05
    arr[:] = crop("lab", (1.05 + 0.06 * lt) if not c2 else 1.55 + 0.06 * lt, 0.5 if not c2 else 0.6, 0.52, t)
    helix(arr, t, min(1, lt / 0.3) * (1 if not c2 else (0.3 if int(t * 14) % 3 == 0 else 0.8)))
    return [lambda: hud(img, t, False), lambda: big(img, t, wt(8, 2), "DNA TEST 1", 540, 340, 200, WHITE), lambda: big(img, t, wt(8, 4), "NO CLEAR MATCH", 540, 560, 150, RED)]
def s_answer(t, arr, img, t0):
    lt = t - t0; c2 = t >= wt(9, 5) - 0.05
    arr[:] = crop("lab", (1.25 - 0.04 * lt) if not c2 else 1.75 + 0.10 * (t - wt(9, 5)), 0.5, 0.5, t)
    return [lambda: hud(img, t, False), lambda: big(img, t, wt(9, 2), "SOLVED: 2026", 540, 350, 190, AMBER, t1=wt(9, 5) - 0.05), lambda: big(img, t, wt(9, 7), "NOT AN EGG", 540, 350, 220, RED)]
def s_animal(t, arr, img, t0):
    lt = t - t0; a_, b_ = wt(10, 4) - 0.05, wt(10, 8) - 0.05
    if t < a_: arr[:] = two("maca", "macb", 1.5 + 0.15 * lt, 0.3, 0.35, t, 0.4)
    elif t < b_: arr[:] = crop("anem", 1.0 + 0.05 * (t - a_), 0.5, 0.45, t)
    elif t < b_ + 1.3: arr[:] = crop("anem", 1.9, 0.30 + 0.06 * (t - b_), 0.42, t)
    else: arr[:] = crop("anem", 1.45 - 0.08 * (t - b_ - 1.3), 0.58, 0.42, t)
    sea(arr, t, 0.6)
    return [lambda: hud(img, t), lambda: big(img, t, wt(10, 1), "DEAD TISSUE", 540, 370, 200, RED, t1=a_), lambda: big(img, t, wt(10, 6), "LEFT BY THIS", 540, 370, 190, WHITE, t1=b_),
            lambda: big(img, t, wt(10, 10), "NEARLY 7 FEET", 540, 370, 190, AMBER), lambda: tg(img, t, a_ + 0.1, "RELICANTHUS DAPHNEAE · ILLUSTRATION", 480, WHITE)]
def s_gone(t, arr, img, t0):
    lt = t - t0; c2 = t >= wt(11, 5) - 0.05
    arr[:] = crop("empty", (1.0 + 0.08 * lt) if not c2 else 1.5 + 0.05 * lt, 0.5, 0.45 if not c2 else 0.4, t) * (1.15 if not c2 else 0.8)
    sea(arr, t, 0.8)
    return [lambda: hud(img, t), lambda: big(img, t, wt(11, 4), "GONE", 540, 370, 250, WHITE, t1=wt(11, 5) - 0.05), lambda: big(img, t, wt(11, 5), "NOBODY KNOWS", 540, 370, 190, RED)]
LOOPCUT = 1.6
def s_loop(t, arr, img, t0):
    u = t - TOTAL
    if t < TOTAL - LOOPCUT:
        arr[:] = crop("wide", 1.3 + 0.35 * (t - t0), 0.5, 0.62, t); sea(arr, t)
        return [lambda: hud(img, t)]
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
def ZOOM(t, a, b, lt, si): return 1.0
_F = [lambda t, a, i: s_hook(t, a, i, t), s_size, s_hole, s_inout, s_robot, s_horror, s_suck, s_question, s_dna, s_answer, s_animal, s_gone, s_loop]
_B = [0.0] + [ps(i) - 0.12 for i in range(1, len(_F))] + [TOTAL]
SC = [(_B[j], _B[j + 1], (_F[0] if j == 0 else (lambda f, t0: (lambda t, a, i: f(t, a, i, t0)))(_F[j], _B[j]))) for j in range(len(_F))]
IMPACTS = [wt(2, 5), wt(3, 4), wt(5, 8), wt(6, 3), wt(9, 7), wt(11, 5)]
