# ---------------- Ep 030 scenes: The Mothman Part 2 - 1967 steel-blue newsreel + engineering blueprint (cold blue, cyan lines, rust, red eyes) ----------------
WJ = json.load(open("words.json"))
def wt(i, k): return WJ[str(i)][k][0]
HL = set("one steel link snapped 46 people died town blamed monster part red-eyed giant wings chasing cars december 15th 1967 rush hour silver bridge ohio river packed 5 gives way folds 31 vehicles down never home mothman sightings 13 months near fell 1975 john keel book legend creature disasters warning coincidence comment word investigators real cause eyebar tiny hidden flaw cracked corroded gave disaster changed bridges america inspected 12-foot stands eyes engineers crack see until".split())
REDW = {"snapped", "died", "monster", "fell", "folds", "never", "warning", "cracked", "corroded", "crack", "disasters"}
NIGHT_T, NIGHT_B = (6, 12, 24), (1, 3, 8)
BODY = (66, 68, 80); EYE = (255, 40, 28); LAMP = (255, 214, 150)
def PP(pts, s):
    if isinstance(pts[0], (int, float, np.floating)): return [v * s for v in pts]
    return [(x * s, y * s) for x, y in pts]
STARS = np.zeros((H, W, 3), np.float32)
_r = np.random.default_rng(29)
for _ in range(200):
    x, y = int(_r.uniform(0, W - 3)), int(_r.uniform(0, 1000)); STARS[y:y + 2, x:x + 2] = _r.uniform(50, 170)
GATE = (1 - np.clip((np.maximum(np.abs(xx - W / 2) - W / 2 + 50, 0) ** 2 + np.maximum(np.abs(yy - H / 2) - H / 2 + 50, 0) ** 2) / 2500, 0, 1))[..., None]

def finish(arr, t, sepia=False):
    if sepia:
        l = arr.mean(2, keepdims=True); arr[:] = l * np.array([1.08, 0.92, 0.70], np.float32)
    else:
        l = arr.mean(2, keepdims=True); arr[:] = (arr * 0.55 + l * 0.45) * np.array([0.86, 1.0, 1.14], np.float32)
    fr = int(t * FPS); r = np.random.default_rng(fr)
    arr *= 0.93 + 0.07 * r.random()  # flicker
    for _ in range(r.integers(1, 4)):  # scratches
        x = int(r.uniform(60, W - 60)); arr[:, x:x + 2] = arr[:, x:x + 2] * 0.6 + 110
    if r.random() < 0.25:  # dust blob
        x, y = int(r.uniform(100, W - 100)), int(r.uniform(100, H - 100)); arr[y:y + 6, x:x + 9] = 10
    dx = int(round(3 * math.sin(fr * 1.7) * r.random()))
    if dx: arr[:] = np.roll(arr, dx, 1)
    arr *= GATE

def sil(arr, fn, col, glowcol=None, blur=30, ga=0.6):
    if glowcol: arr[:] = screen(arr, glow_img(lambda d, s: fn(d, s, glowcol), blur) * ga)
    m = sharp_img(lambda d, s: fn(d, s, (255, 255, 255)))[..., :1] / 255
    arr[:] = arr * (1 - m) + m * np.array(col, np.float32)

def night(arr, t, stars=1.0):
    arr[:] = grad(NIGHT_T, NIGHT_B, 0.9); arr += STARS * stars

# --- the creature (recreation, from witness descriptions) ---
_FOLD = [(130, -820), (175, -760), (190, -600), (185, -420), (170, -250), (150, -120), (120, -40)]
_SPRD = [(130, -820), (330, -980), (560, -1010), (700, -900), (560, -760), (420, -640), (150, -380)]
def moth(d, s, x, y, sc, wing, col):
    def P(px, py): return ((x + px * sc) * s, (y + py * sc) * s)
    for sg in (1, -1):
        pts = [(fx + (sx - fx) * wing, fy + (sy - fy) * wing) for (fx, fy), (sx, sy) in zip(_FOLD, _SPRD)]
        poly = [P(0, -800)] + [P(sg * px, py) for px, py in pts] + [P(sg * 60, -300)]
        d.polygon(poly, fill=col)
    body = [(-105, -880), (105, -880), (150, -700), (125, -420), (85, -160), (70, 0), (20, 0), (8, -300), (-8, -300), (-20, 0), (-70, 0), (-85, -160), (-125, -420), (-150, -700)]
    d.polygon([P(px, py) for px, py in body], fill=col)
    d.ellipse([*P(-80, -980), *P(80, -840)], fill=col)

def draw_moth(arr, t, x, y, sc, wing=0.0, eyek=1.0, rim=0.4):
    sil(arr, lambda d, s, c: moth(d, s, x, y, sc, wing, c), BODY, (170, 190, 230), 22, rim * 1.6)
    ey = y - 860 * sc; ex = 46 * sc; er = max(4, 24 * sc)
    def eyes(d, s, c, r):
        for sg in (-1, 1): d.ellipse(PP((x + sg * ex - r * 1.3, ey - r, x + sg * ex + r * 1.3, ey + r), s), fill=c)
    pulse = eyek * (0.85 + 0.15 * math.sin(t * 7))
    arr[:] = screen(arr, glow_img(lambda d, s: eyes(d, s, EYE, er * 3.2), 60 * max(sc, 0.4), 4) * pulse)
    arr[:] = screen(arr, sharp_img(lambda d, s: eyes(d, s, (255, 70, 50), er)) * pulse)
    arr[:] = screen(arr, sharp_img(lambda d, s: eyes(d, s, (255, 220, 200), er * 0.35)) * pulse)

def beam(arr, x0, y0, x1, y1, w=260, k=1.0, col=LAMP):
    g = glow_img(lambda d, s: d.polygon(PP([(x0 - 30, y0), (x0 + 30, y0), (x1 + w, y1), (x1 - w, y1)], s), fill=col), 50, 4)
    arr[:] = screen(arr, g * 0.55 * k)

def person(d, s, x, y, sc, col):
    d.ellipse(PP((x - 34 * sc, y - 520 * sc, x + 34 * sc, y - 445 * sc), s), fill=col)
    d.polygon(PP([(x - 62 * sc, y - 440 * sc), (x + 62 * sc, y - 440 * sc), (x + 50 * sc, y - 210 * sc), (x + 40 * sc, y), (x + 8 * sc, y), (x, y - 200 * sc), (x - 8 * sc, y), (x - 40 * sc, y), (x - 50 * sc, y - 210 * sc)], s), fill=col)

def car_side(d, s, x, y, sc, col):
    pts = [(-330, 0), (-340, -90), (-300, -120), (-160, -130), (-90, -215), (120, -215), (190, -130), (330, -110), (345, -40), (330, 0)]
    d.polygon(PP([(x + px * sc, y + py * sc) for px, py in pts], s), fill=col)
    for wx in (-200, 210): d.ellipse(PP((x + (wx - 62) * sc, y - 62 * sc, x + (wx + 62) * sc, y + 62 * sc), s), fill=col)

def car_rear(d, s, x, y, sc, col):
    d.polygon(PP([(x - 300 * sc, y), (x - 310 * sc, y - 170 * sc), (x - 190 * sc, y - 210 * sc), (x - 150 * sc, y - 330 * sc), (x + 150 * sc, y - 330 * sc), (x + 190 * sc, y - 210 * sc), (x + 310 * sc, y - 170 * sc), (x + 300 * sc, y)], s), fill=col)

def road(arr, t, speed=1.0, horizon=980):
    sil(arr, lambda d, s, c: d.polygon(PP([(470, horizon), (610, horizon), (W + 500, H), (-500, H)], s), fill=c), (16, 17, 20))
    def dash(d, s, c):
        for j in range(12):
            z = ((j / 12 + t * 0.6 * speed) % 1.0); z2 = z + 0.035
            y1 = horizon + (H - horizon) * z ** 2.2; y2 = horizon + (H - horizon) * z2 ** 2.2
            w1 = 4 + 30 * z ** 2.2; w2 = 4 + 30 * z2 ** 2.2
            d.polygon(PP([(540 - w1, y1), (540 + w1, y1), (540 + w2, y2), (540 - w2, y2)], s), fill=c)
    arr[:] = screen(arr, sharp_img(lambda d, s: dash(d, s, (200, 180, 120))) * 0.8)

def ridge(d, s, y0, col, amp=70, ph=0.0, n=9):
    pts = [(-20, H)] + [(x, y0 - amp * (0.5 + 0.5 * math.sin(x / 170 + ph)) - 25 * math.sin(x / 61 + ph * 2)) for x in range(-20, W + 40, 40)] + [(W + 20, H)]
    d.polygon(PP(pts, s), fill=col)

def trees(d, s, t, base, n, h, col, seed, shift=0.0):
    r = np.random.default_rng(seed)
    for _ in range(n):
        x = (r.uniform(-100, W + 100) + shift) % (W + 300) - 150; hh = h * r.uniform(0.6, 1.2); ww = hh * 0.33
        d.polygon(PP([(x, base - hh), (x + ww, base), (x - ww, base)], s), fill=col)

def big(img, t, t0, text, x, y, size, col, rot=0, t1=None):
    if t < t0 or (t1 is not None and t > t1): return
    k = eout((t - t0) / 0.15); sc = 1.5 - 0.5 * k
    f = font(FONT_BIG, size); b = f.getbbox(text); lay = Image.new("RGBA", (b[2] + 40, b[3] + 40), (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((20, 10), text, font=f, fill=col + (255,), stroke_width=6, stroke_fill=(0, 0, 0, 230))
    lay = lay.resize((int(lay.width * sc), int(lay.height * sc))).rotate(rot, Image.BILINEAR, expand=True)
    lay.putalpha(lay.split()[3].point(lambda v: int(v * min(1, k * 1.4))))
    img.alpha_composite(lay, (int(x - lay.width / 2), int(y - lay.height / 2)))

def series(img):
    tag(img, 1, 0, "REAL MONSTERS #1 · PART 2", (70, 110), AMBER, 38)

def shot_chase(t, arr, u):
    night(arr, t, 0.8)
    sil(arr, lambda d, s, c: ridge(d, s, 1150, c, 80, u * 0.8), (10, 14, 20))
    sil(arr, lambda d, s, c: trees(d, s, t, 1380, 18, 300, c, 7, -u * 900), (6, 9, 12))
    sil(arr, lambda d, s, c: d.rectangle(PP((0, 1380, W, H), s), fill=c), (14, 14, 17))
    cx = 470 + 18 * math.sin(u * 9)
    beam(arr, cx + 330, 1420, W + 300, 1460, 160, 1.0)
    sil(arr, lambda d, s, c: car_side(d, s, cx, 1450 + 4 * math.sin(u * 23), 0.95, c), (48, 50, 60), (255, 210, 150), 16, 0.6)
    arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(PP((cx - 345, 1360, cx - 315, 1390), s), fill=(255, 30, 20)), 30, 2))
    flap = 0.55 + 0.45 * math.sin(u * 7)
    draw_moth(arr, t, 560 + 60 * math.sin(u * 1.3), 1170 + 30 * math.sin(u * 7 + 1), 0.62, flap, 1.0, 0.7)

def speedo(img, t, t0):
    if t < t0: return
    k = ease((t - t0) / 1.2); lay = Image.new("RGBA", (420, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.pieslice((20, 20, 400, 400), 180, 360, fill=(10, 10, 12, 200), outline=AMBER + (255,), width=6)
    for j in range(11):
        a = math.pi * (1 - j / 10); d.line((210 + 150 * math.cos(a), 210 - 150 * math.sin(a), 210 + 180 * math.cos(a), 210 - 180 * math.sin(a)), fill=WHITE + (255,), width=4)
    a = math.pi * (1 - 0.95 * k); d.line((210, 210, 210 + 165 * math.cos(a), 210 - 165 * math.sin(a)), fill=RED + (255,), width=8)
    f = font(FONT_BIG, 64); s_ = f"{int(100 * k)} MPH"; b = d.textbbox((0, 0), s_, font=f)
    d.text((210 - (b[2] - b[0]) / 2, 215), s_, font=f, fill=AMBER + (255,), stroke_width=4, stroke_fill=(0, 0, 0, 255))
    img.alpha_composite(lay, (330, 300))

def silver_bridge(d, s, c, drop=0.0, rot=0.0):
    for tx in (300, 780):
        d.rectangle(PP((tx - 18, 700, tx + 18, 1300 + drop), s), fill=c)
    for a, b in ((-60, 300), (300, 780), (780, 1140)):
        pts = []
        for j in range(21):
            u = j / 20; x = a + (b - a) * u
            y = (720 + 360 * (4 * u * (1 - u))) if (a, b) == (300, 780) else (720 + (1 - u) * 400 if a < 300 else 720 + u * 400)
            pts.append((x, y + drop * (0.3 + 0.7 * math.sin(math.pi * u))))
        d.line(PP(pts, s), fill=c, width=max(1, int(14 * s)))
    d.polygon(PP([(-60, 1180 + drop * 0.2), (1140, 1180 + drop * 0.2 + rot), (1140, 1210 + drop * 0.2 + rot), (-60, 1210 + drop * 0.2)], s), fill=c)

# ---------------- scenes ----------------
GRID = np.zeros((H, W, 3), np.float32)
GRID[::60, :] = (30, 70, 110); GRID[:, ::60] = (30, 70, 110)
def blueprint(arr):
    arr[:] = grad((10, 36, 70), (4, 14, 30)); arr += GRID * 0.6

def link(d, s, cx, cy, sc, c, gap=0.0, rot=0.0):
    # an eyebar: long flat bar with a round eye at each end (side view)
    for sg in (-1, 1):
        ox = sg * gap * 60
        ex = cx + sg * 300 * sc + ox
        d.ellipse(PP((ex - 95 * sc, cy - 95 * sc + sg * rot, ex + 95 * sc, cy + 95 * sc + sg * rot), s), fill=c)
        x0, x1 = (cx + ox, ex) if sg > 0 else (ex, cx + ox)
        d.polygon(PP([(x0, cy - 45 * sc + sg * rot * 0.5), (x1, cy - 45 * sc + sg * rot), (x1, cy + 45 * sc + sg * rot), (x0, cy + 45 * sc + sg * rot * 0.5)], s), fill=c)

def pin_holes(d, s, cx, cy, sc, c, gap=0.0, rot=0.0):
    for sg in (-1, 1):
        ex = cx + sg * 300 * sc + sg * gap * 60
        d.ellipse(PP((ex - 35 * sc, cy - 35 * sc + sg * rot, ex + 35 * sc, cy + 35 * sc + sg * rot), s), fill=c)

def river_town(arr, t, lights=1.0):
    arr[:] = grad((22, 26, 44), (4, 6, 12))
    arr[:] = screen(arr, sharp_img(lambda d, s: d.rectangle(PP((0, 1300, W, H), s), fill=(8, 16, 28))))
    arr[:] = screen(arr, glow_img(lambda d, s: [d.ellipse(PP((x - 8, 1180, x + 8, 1196), s), fill=(255, 200, 120)) for x in range(0, W, 60)], 20, 2) * lights)

SNAP = wt(0, 3)
def s_hook(t, arr, img, u):
    if u < wt(0, 4) - 0.1:
        river_town(arr, t)
        sil(arr, lambda d, s, c: silver_bridge(d, s, c), (14, 14, 20))
        draw_moth(arr, t, 540, 1185, 0.6, 0.35, 1.3, 0.8)
        g = ease((u - SNAP) / 0.25) if u >= SNAP else 0.0
        sil(arr, lambda d, s, c: link(d, s, 540, 1540, 1.05, c, g, 60 * g), (120, 130, 145), (120, 200, 255), 24, 0.5)
        sil(arr, lambda d, s, c: pin_holes(d, s, 540, 1540, 1.05, c, g, 60 * g), (10, 12, 16))
        if g > 0: arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(PP((440, 1440, 640, 1640), s), fill=(255, 150, 60)), 60, 4) * (1 - g) * 2)
    else:
        river_town(arr, t, 0.2)
        sil(arr, lambda d, s, c: silver_bridge(d, s, c, 700, 300), (14, 14, 20))
    finish(arr, t)
    out = [lambda: series(img)]
    if u >= -0.01:
        out.append(lambda: big(img, t, wt(0, 4), "46 DEAD", 540, 520, 190, RED))
        out.append(lambda: tag(img, t, 0.05, "RECREATION", (70, 170), WHITE, 30))
    return out

def s_blame(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((24, 20, 36), (4, 4, 10))
    sil(arr, lambda d, s, c: [d.rectangle(PP((x, 1500 - h, x + 110, H), s), fill=c) for x, h in ((0, 200), (130, 300), (270, 160), (420, 260), (560, 190), (700, 320), (850, 220), (980, 180))], (10, 10, 14))
    draw_moth(arr, t, 540, 1850 - 40 * lt, 1.2, 0.9, 1.0, 0.6)
    finish(arr, t)
    return [lambda: series(img), lambda: big(img, t, wt(1, 5), "A MONSTER", 540, 420, 170, RED)]

def s_recap(t, arr, img, t0):
    shot_chase(t, arr, t - t0 + 3); finish(arr, t)
    return [lambda: series(img), lambda: big(img, t, t0 + 0.1, "PART 1", 540, 420, 130, AMBER)]

def bridge_traffic(arr, t, lt, lights=1.0):
    river_town(arr, t, lights)
    sil(arr, lambda d, s, c: silver_bridge(d, s, c), (16, 16, 22), (90, 110, 150), 20, 0.3)
    arr[:] = screen(arr, glow_img(lambda d, s: [d.ellipse(PP(((x + lt * 70) % 1200 - 60, 1150, (x + lt * 70) % 1200 - 30, 1175), s), fill=(255, 230, 170)) for x in range(0, 1200, 45)], 16, 2) * 1.2)

def s_date(t, arr, img, t0):
    lt = t - t0; bridge_traffic(arr, t, lt); finish(arr, t)
    return [lambda: series(img), lambda: big(img, t, wt(3, 0), "DEC 15, 1967", 540, 430, 150, WHITE),
            lambda: big(img, t, wt(3, 3), "RUSH HOUR", 540, 620, 110, AMBER)]

def s_traffic(t, arr, img, t0):
    lt = t - t0; bridge_traffic(arr, t, lt + 3); finish(arr, t)
    return [lambda: series(img), lambda: tag(img, t, t0 + 0.1, "THE SILVER BRIDGE · OPENED 1928", (70, 240), AMBER, 36),
            lambda: tag(img, t, wt(4, 5), "OHIO RIVER", (380, 1380), CYAN, 40)]

def s_collapse(t, arr, img, t0):
    lt = t - t0; fall = ease((t - wt(5, 5)) / 1.4) if t >= wt(5, 5) else 0
    river_town(arr, t, 1 - fall)
    sil(arr, lambda d, s, c: silver_bridge(d, s, c, 700 * fall, 300 * fall), (16, 16, 22))
    if fall > 0:
        arr[:] = screen(arr, glow_img(lambda d, s: d.rectangle(PP((0, 1260, W, 1340), s), fill=(160, 190, 220)), 40, 4) * math.sin(math.pi * min(1, fall)) * 0.8)
    finish(arr, t)
    return [lambda: series(img), lambda: big(img, t, wt(5, 2), "~5 P.M.", 540, 430, 140, WHITE)]

def s_count(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((6, 12, 22), (2, 4, 8))
    for j in range(46):
        x = 140 + (j % 8) * 115; y = 650 + (j // 8) * 140
        on = t >= wt(6, 4) + j * 0.03
        if on: arr[:] = screen(arr, glow_img(lambda d, s, x=x, y=y: d.ellipse(PP((x - 16, y - 16, x + 16, y + 16), s), fill=(255, 170, 80)), 26, 2) * (0.8 + 0.2 * math.sin(t * 6 + j)))
    finish(arr, t)
    return [lambda: series(img), lambda: big(img, t, wt(6, 0), "31 VEHICLES", 540, 360, 130, WHITE),
            lambda: big(img, t, wt(6, 4), "46 LIVES", 540, 1620, 150, RED)]

def s_months(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((30, 26, 22), (8, 7, 6))
    n = min(13, int(13 * ease((t - wt(7, 2)) / 2.4)) if t >= wt(7, 2) else 0)
    MO = ["NOV 1966", "DEC", "JAN 1967", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC 1967"]
    def cal():
        d = ImageDraw.Draw(img)
        d.rounded_rectangle((240, 620, 840, 1100), radius=20, fill=(225, 218, 200, 255))
        d.rectangle((240, 620, 840, 760), fill=(170, 30, 30, 255))
        f = font(FONT_BIG, 100); m = MO[n]; b = d.textbbox((0, 0), m, font=f)
        d.text((540 - (b[2] - b[0]) / 2, 820), m, font=f, fill=(20, 16, 12, 255))
    finish(arr, t)
    return [lambda: series(img), cal, lambda: big(img, t, wt(7, 7), "13 MONTHS", 540, 420, 140, AMBER)]

def s_near(t, arr, img, t0):
    lt = t - t0; river_town(arr, t)
    sil(arr, lambda d, s, c: silver_bridge(d, s, c), (14, 14, 20))
    draw_moth(arr, t, 300, 705, 0.36 + 0.06 * ease(lt / 3), 0.3, ease(lt / 1.2), 0.7)
    finish(arr, t)
    return [lambda: series(img), lambda: tag(img, t, t0 + 0.2, "CLAIMED SIGHTINGS · UNVERIFIED", (70, 240), AMBER, 34)]

def s_book(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((26, 22, 30), (6, 5, 8))
    def cover():
        d = ImageDraw.Draw(img); y = 520 - int(10 * lt)
        d.rectangle((250, y, 830, y + 840), fill=(20, 20, 24, 255), outline=(200, 190, 170, 255), width=6)
        f = font(FONT_BIG, 86)
        for j, ln in enumerate(("THE", "MOTHMAN", "PROPHECIES")):
            b = d.textbbox((0, 0), ln, font=f); d.text((540 - (b[2] - b[0]) / 2, y + 60 + j * 105), ln, font=f, fill=(230, 220, 200, 255))
        d.text((410, y + 760), "JOHN KEEL · 1975", font=font(FONT_SM, 34), fill=AMBER + (255,))
        for sg in (-1, 1): d.ellipse((540 + sg * 70 - 34, y + 520 - 22, 540 + sg * 70 + 34, y + 520 + 22), fill=(255, 50, 30, 255))
    finish(arr, t)
    return [lambda: series(img), cover, lambda: tag(img, t, t0 + 0.2, "ILLUSTRATION · NOT THE REAL COVER", (70, 240), WHITE, 28),
            lambda: big(img, t, wt(9, 13), "BEFORE DISASTERS", 540, 1600, 110, RED)]

def s_question(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((12, 6, 8), (2, 2, 4))
    draw_moth(arr, t, 290, 1500, 0.62, 0.8, 1.0, 0.6)
    sil(arr, lambda d, s, c: link(d, s, 800, 1100, 0.6, c, 0.3, 30), (120, 130, 145), (120, 200, 255), 20, 0.4)
    arr[:, 535:545] = 200
    finish(arr, t)
    return [lambda: series(img), lambda: big(img, t, wt(10, 0), "WARNING", 290, 480, 110, RED),
            lambda: big(img, t, wt(10, 2), "COINCIDENCE?", 800, 480, 90, AMBER),
            lambda: big(img, t, wt(10, 3), "COMMENT ONE WORD", 540, 1750, 90, WHITE)]

def s_eyebar(t, arr, img, t0):
    lt = t - t0; blueprint(arr)
    zk = 1.0 + 0.15 * ease((t - wt(11, 8)) / 1.2) if t >= wt(11, 8) else 1.0
    def bp_draw(d, s, c):
        link(d, s, 540, 1000, 1.25 * zk, c)
    m = sharp_img(lambda d, s: bp_draw(d, s, (255, 255, 255)))[..., :1] / 255
    inner = sharp_img(lambda d, s: link(d, s, 540, 1000, 1.25 * zk - 0.04, (255, 255, 255)))[..., :1] / 255
    arr[:] = arr * (1 - (m - inner)) + (m - inner) * np.array([200, 235, 255], np.float32)
    sil(arr, lambda d, s, c: pin_holes(d, s, 540, 1000, 1.25 * zk, c), (200, 235, 255))
    if t >= wt(11, 10):
        k = ease((t - wt(11, 10)) / 0.6); cx = 540 + 300 * 1.25 * zk - 95 * 1.25 * zk
        sil(arr, lambda d, s, c: d.line(PP([(cx, 1000 - 20), (cx - 18 * k, 1000 - 60 * k), (cx - 6 * k, 1000 - 100 * k)], s), fill=c, width=6), (255, 70, 50), (255, 80, 40), 16, 0.8)
    finish(arr, t)
    return [lambda: series(img), lambda: tag(img, t, t0 + 0.1, "EYEBAR · SUSPENSION CHAIN LINK", (70, 240), CYAN, 36),
            lambda: big(img, t, wt(11, 10), "TINY FLAW", 540, 1520, 140, RED)]

def s_corrode(t, arr, img, t0):
    lt = t - t0; blueprint(arr)
    k = ease(lt / 3.2)
    sil(arr, lambda d, s, c: d.ellipse(PP((240, 700, 840, 1300), s), fill=c), (130, 140, 150), (120, 200, 255), 20, 0.4)
    sil(arr, lambda d, s, c: d.ellipse(PP((420, 880, 660, 1120), s), fill=c), (10, 20, 36))
    rng2 = np.random.default_rng(3)
    spots = [(rng2.uniform(260, 820), rng2.uniform(720, 1280), rng2.uniform(10, 40)) for _ in range(40)]
    sil(arr, lambda d, s, c: [d.ellipse(PP((x - r, y - r, x + r, y + r), s), fill=c) for x, y, r in spots[:int(40 * k)]], (150, 70, 30))
    sil(arr, lambda d, s, c: d.line(PP([(660, 1000), (700, 980), (740, 1010), (790 * k + 660 * (1 - k), 990)], s), fill=c, width=8), (20, 10, 8), (255, 80, 40), 14, 0.6)
    finish(arr, t)
    yr = int(1928 + 39 * k)
    return [lambda: series(img), lambda: big(img, t, t0 + 0.05, f"{yr}", 540, 430, 170, AMBER),
            lambda: big(img, t, wt(12, 4), "CRACK + RUST", 540, 1560, 120, RED)]

def s_inspect(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((14, 30, 40), (4, 8, 12))
    def icons():
        d = ImageDraw.Draw(img)
        for j in range(12):
            x = 170 + (j % 3) * 370; y = 560 + (j // 3) * 230
            d.arc((x - 120, y - 70, x + 120, y + 110), 200, 340, fill=(200, 220, 235, 255), width=8)
            d.line((x - 140, y + 40, x + 140, y + 40), fill=(200, 220, 235, 255), width=8)
            if t >= t0 + 0.4 + j * 0.2: d.line((x + 60, y - 50, x + 85, y - 20, x + 135, y - 90), fill=(110, 230, 120, 255), width=14, joint="curve")
    finish(arr, t)
    return [lambda: series(img), icons, lambda: tag(img, t, t0 + 0.1, "U.S. BRIDGE INSPECTION RULES FOLLOWED", (70, 240), AMBER, 34)]

def statue(d, s, c):
    d.rectangle(PP((380, 1600, 700, 1760), s), fill=c)
    moth(d, s, 540, 1600, 0.95, 0.55, c)
def s_statue(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((40, 50, 70), (10, 12, 18))
    sil(arr, statue, (150, 160, 175), (220, 230, 255), 26, 0.6)
    arr[:] = screen(arr, glow_img(lambda d, s: d.polygon(PP([(470, 640), (520, 640), (640, 1500), (560, 1500)], s), fill=(255, 255, 255)), 30, 4) * 0.25 * (0.5 + 0.5 * math.sin(lt * 2)))
    ey = 1600 - 860 * 0.95
    arr[:] = screen(arr, glow_img(lambda d, s: [d.ellipse(PP((540 + sg * 44 - 30, ey - 20, 540 + sg * 44 + 30, ey + 20), s), fill=EYE) for sg in (-1, 1)], 30, 2) * 1.3)
    finish(arr, t)
    return [lambda: series(img), lambda: big(img, t, wt(14, 2), "12-FOOT STEEL", 540, 400, 130, WHITE),
            lambda: tag(img, t, t0 + 0.2, "POINT PLEASANT TOWN SQUARE", (70, 240), AMBER, 34)]

def s_final(t, arr, img, t0):
    lt = t - t0; river_town(arr, t)
    sil(arr, lambda d, s, c: silver_bridge(d, s, c), (14, 14, 20))
    draw_moth(arr, t, 540, 1185, 0.6, 0.35, 1.3 * ease(lt / 1.5), 0.8)
    sil(arr, lambda d, s, c: link(d, s, 540, 1540, 1.05, c), (120, 130, 145), (120, 200, 255), 24, 0.5 * ease(lt / 2))
    sil(arr, lambda d, s, c: pin_holes(d, s, 540, 1540, 1.05, c), (10, 12, 16))
    finish(arr, t)
    return [lambda: series(img), lambda: big(img, t, wt(15, 6), "WARNING?", 300, 430, 110, RED), lambda: big(img, t, wt(15, 12), "OR A CRACK?", 760, 600, 110, CYAN)]

def s_loop(t, arr, img, t0):
    u = t - TOTAL
    out = s_hook(t, arr, img, u)
    a = 1 - ease((t - (TOTAL - 0.35)) / 0.3)
    def endtxt():
        if t < t0 + 0.2: return
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); k = eout((t - t0 - 0.2) / 0.3)
        def c(y, s, f, col):
            b = d.textbbox((0, 0), s, font=f); d.text(((W - (b[2] - b[0])) // 2, y), s, font=f, fill=col + (int(255 * k),), stroke_width=6, stroke_fill=(0, 0, 0, int(220 * k)))
        d.rounded_rectangle((60, 1540, 1020, 1850), radius=30, fill=(0, 0, 0, int(170 * k)))
        d.rectangle((530, 1580, 550, 1622), fill=(230, 215, 190, int(255 * k))); d.ellipse((533, 1556, 547, 1580), fill=(255, 190, 90, int(255 * k)))
        c(1630, "FOLLOW FOR EPISODE 031", font(FONT_BIG, 84), AMBER)
        c(1760, "REAL STORIES. UNANSWERED QUESTIONS.", font(FONT_SMB, 40), WHITE)
        lay.putalpha(lay.split()[3].point(lambda v: int(v * a))); img.alpha_composite(lay)
    return out + [endtxt]

def ZOOM(t, a, b, lt, si):
    if si == 0: return 1.005 + 0.05 * ease(t / 5)
    if si == len(SC) - 1: return 1.005
    return 1.005 + 0.06 * ease(lt / max(1, b - a)) + 0.004 * math.sin(t * 1.3)

LOOP0 = TOTAL - 2.2
_B = [0.0, ps(1) - 0.1, ps(2) - 0.1, ps(3) - 0.1, ps(4) - 0.1, ps(5) - 0.1, ps(6) - 0.1, ps(7) - 0.1, ps(8) - 0.1, ps(9) - 0.1, ps(10) - 0.15, ps(11) - 0.15, ps(12) - 0.1, ps(13) - 0.1, ps(14) - 0.1, ps(15) - 0.1, LOOP0, TOTAL]
_F = [lambda t, a, i: s_hook(t, a, i, t), s_blame, s_recap, s_date, s_traffic, s_collapse, s_count, s_months, s_near, s_book, s_question, s_eyebar, s_corrode, s_inspect, s_statue, s_final, s_loop]
SC = [(_B[j], _B[j + 1], (_F[0] if j == 0 else (lambda f, t0: (lambda t, a, i: f(t, a, i, t0)))(_F[j], _B[j]))) for j in range(len(_F))]
IMPACTS = [SNAP, wt(1, 5), wt(5, 5), wt(6, 4), wt(11, 10)]
