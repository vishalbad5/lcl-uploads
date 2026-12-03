# ---------------- Ep 029 scenes: The Mothman Part 1 - 1966 cine-film night drive (blue-black, headlight amber, red eyes, film gate) ----------------
WJ = json.load(open("words.json"))
def wt(i, k): return WJ[str(i)][k][0]
HL = set("two red eyes ten-foot wings chasing car 100 miles hour point pleasant west virginia november 15th 1966 couples wartime explosives tnt area empty power plant something stands headlights taller man grey wings folded eyes glowing floor follows town man-sized bird editor mothman report again monster comment one word wildlife biologist sandhill crane tall patch head sheriff giant heron insisted no 13 months bridge fell part two next saw".split())
REDW = {"red", "chasing", "something", "glowing", "mothman", "monster", "fell", "no"}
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
        arr *= np.array([0.92, 0.98, 1.08], np.float32)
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
    tag(img, 1, 0, "REAL MONSTERS #1 · PART 1", (70, 110), AMBER, 38)

# ---------------- scenes ----------------
CUT1, CUT2 = wt(0, 3) - 0.05, wt(0, 5) - 0.05
def shot_eyes(t, arr, u, zoom=1.0):
    night(arr, t, 0.6)
    arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(PP((140, 500, 940, 1300), s), fill=(60, 20, 30)), 160, 8))
    beam(arr, 540, H + 200, 540, 900, 520, 0.5)
    draw_moth(arr, t, 540 + 8 * math.sin(u * 0.9), 2350 + 40 * u, 2.25 * zoom, 0.1, 1.2, 0.5)
def shot_wings(t, arr, u):
    night(arr, t, 1.0)
    sil(arr, lambda d, s, c: trees(d, s, t, 1750, 14, 420, c, 3), (8, 12, 16))
    k = eout((u - CUT1) / 0.6)
    draw_moth(arr, t, 540, 1520, 0.95, 0.15 + 0.85 * k, 1.0, 0.6)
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

def s_hook(t, arr, img, u):
    if u < CUT1: shot_eyes(t, arr, u)
    elif u < CUT2: shot_wings(t, arr, u)
    else: shot_chase(t, arr, u)
    finish(arr, t)
    out = [lambda: series(img)]
    if u >= -0.01:
        if CUT1 <= u < CUT2:
            out.append(lambda: big(img, t, CUT1 + 0.05, "10-FOOT WINGS", 540, 520, 130, AMBER))
        if u >= CUT2:
            out.append(lambda: speedo(img, t, wt(0, 10)))
            out.append(lambda: tag(img, t, CUT2 + 0.1, "RECREATION · WITNESS DESCRIPTIONS", (70, 170), WHITE, 30))
    return out

def s_date(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((10, 16, 26), (3, 5, 10))
    def mp(d, s, c):
        pts = [(1100, 300 + 40 * j * 0 + 0) for j in range(1)]
        river = [(-40, 1500), (200, 1380), (420, 1180), (520, 900), (600, 600), (760, 380), (1120, 260)]
        d.line(PP([p for p in river], s), fill=c, width=int(70 * s) or 1, joint="curve")
    arr[:] = screen(arr, sharp_img(lambda d, s: mp(d, s, (30, 60, 90))))
    arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(PP((560, 820, 640, 900), s), fill=(255, 160, 60)), 40, 2) * (0.7 + 0.3 * math.sin(t * 5)))
    arr[:] = screen(arr, sharp_img(lambda d, s: d.ellipse(PP((585, 845, 615, 875), s), fill=(255, 220, 160))))
    finish(arr, t)
    return [lambda: series(img), lambda: tag(img, t, t0 + 0.2, "POINT PLEASANT", (650, 830), AMBER, 44),
            lambda: tag(img, t, t0 + 0.6, "OHIO RIVER", (140, 1240), CYAN, 34),
            lambda: big(img, t, wt(1, 4), "NOV 15, 1966", 540, 470, 140, WHITE)]

def s_drive(t, arr, img, t0):
    lt = t - t0; night(arr, t, 1.0)
    sil(arr, lambda d, s, c: ridge(d, s, 990, c, 60, 1.0), (9, 12, 18))
    road(arr, t, 1.0)
    beam(arr, 440, 1500, 540, 1000, 120, 0.8)
    sil(arr, lambda d, s, c: car_rear(d, s, 540 + 10 * math.sin(lt * 2), 1760, 1.4, c), (16, 17, 22))
    for sg in (-1, 1):
        arr[:] = screen(arr, glow_img(lambda d, s, sg=sg: d.ellipse(PP((540 + sg * 340 - 40, 1500, 540 + sg * 340 + 40, 1560), s), fill=(255, 30, 20)), 50, 2))
    for j, x in enumerate((380, 700)):
        sil(arr, lambda d, s, c, x=x: (d.ellipse(PP((x - 50, 1340, x + 50, 1450), s), fill=c)), (5, 5, 7))
    finish(arr, t)
    return [lambda: series(img), lambda: big(img, t, wt(2, 2), "2 COUPLES", 540, 460, 150, AMBER)]

def bunker(d, s, x, y, w, c):
    d.chord(PP((x - w, y - w * 0.8, x + w, y + w * 0.8), s), 180, 360, fill=c)
def s_tnt(t, arr, img, t0):
    lt = t - t0; night(arr, t, 0.9)
    sil(arr, lambda d, s, c: [bunker(d, s, x, 1350 + 20 * j, 150 + 30 * (j % 3), c) for j, x in enumerate((100 - lt * 60, 420 - lt * 60, 760 - lt * 60, 1080 - lt * 60, 1400 - lt * 60))], (20, 24, 22), (90, 120, 100), 20, 0.3)
    sil(arr, lambda d, s, c: d.rectangle(PP((0, 1350, W, H), s), fill=c), (10, 12, 11))
    beam(arr, 540, H + 50, 620, 1250, 380, 0.9)
    def sign(d, s, c):
        d.rectangle(PP((640, 760, 660, 1400), s), fill=c); d.rectangle(PP((430, 690, 870, 830), s), fill=c)
    sil(arr, sign, (200, 190, 150))
    finish(arr, t)
    return [lambda: series(img), lambda: big(img, t, t0 + 0.1, "TNT AREA", 650, 760, 110, (40, 30, 20)),
            lambda: tag(img, t, t0 + 0.3, "OLD WWII EXPLOSIVES PLANT · 7 MILES NORTH", (70, 400), AMBER, 34)]

def plant(d, s, c, x0=0):
    d.rectangle(PP((x0 + 120, 950, x0 + 820, 1500), s), fill=c)
    for j, cx in enumerate((260, 420, 580)): d.rectangle(PP((x0 + cx, 520 + j * 40, x0 + cx + 70, 960), s), fill=c)
    d.rectangle(PP((x0 + 860, 1150, x0 + 1100, 1500), s), fill=c)
def s_plant(t, arr, img, t0):
    lt = t - t0; night(arr, t, 0.9)
    sil(arr, lambda d, s, c: plant(d, s, c, -30 * lt), (14, 16, 22), (70, 80, 110), 30, 0.3)
    sil(arr, lambda d, s, c: d.rectangle(PP((0, 1500, W, H), s), fill=c), (12, 12, 14))
    beam(arr, 540, H + 80, 540, 1300, 360, 1.0)
    rise = ease((t - wt(3, 5) + 0.2) / 1.2)
    draw_moth(arr, t, 540, 1660 + 260 * (1 - rise), 0.55 + 0.25 * rise, 0.05, rise, 0.9)
    finish(arr, t)
    return [lambda: series(img), lambda: big(img, t, wt(3, 5), "SOMETHING", 540, 420, 150, RED)]

def s_tall(t, arr, img, t0):
    lt = t - t0; night(arr, t, 0.7)
    sil(arr, lambda d, s, c: d.rectangle(PP((0, 1650, W, H), s), fill=c), (12, 12, 14))
    beam(arr, 0, H, 400, 1100, 420, 0.9)
    sil(arr, lambda d, s, c: person(d, s, 250, 1650, 1.75, c), (8, 8, 10), (255, 200, 140), 20, 0.4)
    wing = 0.1 if t < wt(4, 5) else 0.1 + 0.15 * ease((t - wt(4, 5)) / 0.8)
    draw_moth(arr, t, 700, 1650, 1.15, wing, 0.9, 0.8)
    def ruler():
        d = ImageDraw.Draw(img)
        for yy_, lab in ((1650 - 910, "6 FT"), (1650 - int(1150 * 0.98), "7 FT")):
            d.line((80, yy_, 1000, yy_), fill=AMBER + (200,), width=4)
        d.text((80, 1650 - 1210), "6-7 FT TALL (CLAIMED)", font=font(FONT_SM, 34), fill=AMBER + (255,), stroke_width=3, stroke_fill=(0, 0, 0, 255))
    finish(arr, t)
    return [lambda: series(img), ruler, lambda: big(img, t, wt(4, 4), "GREY", 820, 300, 120, WHITE)]

def s_eyes(t, arr, img, t0):
    lt = t - t0; shot_eyes(t, arr, lt * 0.3, 1.0 + 0.25 * ease(lt / 2.5)); finish(arr, t)
    return [lambda: series(img)]

def s_chase(t, arr, img, t0):
    u = t - t0 + 3; shot_chase(t, arr, u); finish(arr, t)
    return [lambda: series(img), lambda: tag(img, t, wt(6, 3), "THEY CLAIM IT FOLLOWED THEM", (70, 240), AMBER, 36)]

def paper(d, s, c, hl=True):
    d.rectangle(PP((90, 300, 990, 1500), s), fill=c)
def s_paper(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((40, 34, 26), (12, 10, 8))
    arr[:] = screen(arr, sharp_img(lambda d, s: d.rectangle(PP((90, 300 + 10 * lt, 990, 1500 + 10 * lt), s), fill=(205, 196, 176))))
    def cols():
        d = ImageDraw.Draw(img); y0 = int(300 + 10 * lt)
        d.text((130, y0 + 30), "POINT PLEASANT REGISTER  ·  NOV 16, 1966", font=font(FONT_SM, 30), fill=(40, 34, 28, 255))
        d.line((130, y0 + 80, 950, y0 + 80), fill=(40, 34, 28, 255), width=4)
        f = font(FONT_BIG, 96)
        for j, ln in enumerate(("COUPLES SEE", "MAN-SIZED BIRD...", "CREATURE...", "SOMETHING!")):
            d.text((130, y0 + 110 + j * 125), ln, font=f, fill=(20, 16, 12, 255))
        for j in range(12):
            for c_ in range(3):
                d.line((130 + c_ * 280, y0 + 650 + j * 40, 370 + c_ * 280, y0 + 650 + j * 40), fill=(90, 80, 70, 255), width=12)
    finish(arr, t, sepia=True)
    return [cols, lambda: tag(img, t, t0 + 0.2, "THE REAL HEADLINE", (70, 200), AMBER, 36)]

def s_name(t, arr, img, t0):
    lt = t - t0; night(arr, t, 0.8)
    draw_moth(arr, t, 540, 1800, 1.0, 0.95, 1.0, 0.6)
    finish(arr, t)
    return [lambda: series(img), lambda: tag(img, t, t0 + 0.1, "NAMED BY A NEWSPAPER EDITOR", (70, 240), AMBER, 36),
            lambda: big(img, t, wt(7, 17), "MOTHMAN", 540, 430, 210, RED, -4)]

PINS = [(520 + 180 * math.cos(j * 2.4) * (0.4 + j / 18), 860 + 260 * math.sin(j * 2.4) * (0.4 + j / 18)) for j in range(18)]
def s_map(t, arr, img, t0):
    lt = t - t0; s_date(t, arr, img, t0)
    arr *= 1.0
    n = int(len(PINS) * ease(lt / 2.8))
    def pins():
        d = ImageDraw.Draw(img)
        for (x, y) in PINS[:n]:
            d.ellipse((x - 16, y - 16, x + 16, y + 16), fill=RED + (255,), outline=(0, 0, 0, 255), width=4)
    return [lambda: series(img), pins, lambda: big(img, t, wt(8, 7), "AGAIN & AGAIN", 540, 470, 130, AMBER)]

def s_question(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((12, 6, 8), (2, 2, 4))
    arr[:540 * 0 + H, :W // 2] *= 1.0
    draw_moth(arr, t, 290, 1500, 0.62, 0.8, 1.0, 0.6)
    def crane_s(d, s, c): crane(d, s, 800, 1500, 0.75, c)
    sil(arr, crane_s, (60, 62, 66), (160, 170, 190), 20, 0.4)
    arr[:, 535:545] = 200
    finish(arr, t)
    return [lambda: series(img), lambda: big(img, t, wt(9, 0), "MONSTER", 290, 480, 120, RED),
            lambda: big(img, t, wt(9, 2), "BIRD?", 800, 480, 120, AMBER),
            lambda: big(img, t, wt(9, 3), "COMMENT ONE WORD", 540, 1750, 90, WHITE)]

def crane(d, s, x, y, sc, c, red=None):
    def P(px, py): return ((x + px * sc) * s, (y + py * sc) * s)
    d.line([P(-20, 0), P(-10, -480)], fill=c, width=max(1, int(14 * sc * s))); d.line([P(30, 0), P(20, -480)], fill=c, width=max(1, int(14 * sc * s)))
    d.ellipse([*P(-170, -720), *P(170, -460)], fill=c)
    d.polygon([P(-170, -620), P(-300, -560), P(-160, -540)], fill=c)
    d.line([P(120, -660), P(150, -900), P(130, -1100)], fill=c, width=max(1, int(34 * sc * s)), joint="curve")
    d.ellipse([*P(95, -1160), *P(175, -1080)], fill=c)
    d.polygon([P(170, -1130), P(330, -1110), P(170, -1100)], fill=c)
    if red: d.ellipse([*P(110, -1170), *P(160, -1135)], fill=red)

def s_crane(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((40, 52, 70), (14, 18, 24))
    sil(arr, lambda d, s, c: ridge(d, s, 1400, c, 50, 2.0), (24, 30, 36))
    close = t >= wt(10, 15) - 0.1
    if not close:
        sil(arr, lambda d, s, c: person(d, s, 300, 1750, 2.1, c), (14, 14, 18))
        sil(arr, lambda d, s, c: crane(d, s, 700, 1750, 0.95, c), (70, 72, 78), (180, 190, 210), 20, 0.3)
        sil(arr, lambda d, s, c: crane(d, s, 700, 1750, 0.95, (0, 0, 0), c), (210, 30, 30))
    else:
        k = ease((t - wt(10, 15)) / 0.8)
        sil(arr, lambda d, s, c: crane(d, s, 200, 2900, 2.4 + 0.2 * k, c), (70, 72, 78), (180, 190, 210), 20, 0.3)
        sil(arr, lambda d, s, c: crane(d, s, 200, 2900, 2.4 + 0.2 * k, (0, 0, 0), c), (220, 30, 30))
    finish(arr, t)
    out = [lambda: series(img), lambda: tag(img, t, t0 + 0.2, "WVU BIOLOGIST ROBERT L. SMITH", (70, 240), AMBER, 34)]
    if not close: out.append(lambda: big(img, t, wt(10, 7), "SANDHILL CRANE", 540, 430, 120, WHITE))
    else: out.append(lambda: big(img, t, wt(10, 17), "RED PATCH", 540, 430, 140, RED))
    return out

def heron(d, s, x, y, sc, c):
    def P(px, py): return ((x + px * sc) * s, (y + py * sc) * s)
    for lx in (-15, 25): d.line([P(lx, 0), P(lx * 0.5, -420)], fill=c, width=max(1, int(12 * sc * s)))
    d.ellipse([*P(-150, -640), *P(150, -400)], fill=c)
    d.line([P(110, -600), P(60, -760), P(150, -860), P(90, -960)], fill=c, width=max(1, int(30 * sc * s)), joint="curve")
    d.ellipse([*P(60, -1010), *P(140, -930)], fill=c); d.polygon([P(130, -990), P(330, -960), P(130, -950)], fill=c)
def s_heron(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((20, 26, 30), (6, 8, 10))
    arr[:] = screen(arr, sharp_img(lambda d, s: d.rectangle(PP((0, 1500, W, H), s), fill=(14, 22, 30))))
    sil(arr, lambda d, s, c: heron(d, s, 620 - 30 * lt, 1600, 1.1, c), (40, 46, 50), (160, 170, 190), 20, 0.4)
    def badge(d, s, c):
        cx, cy, r = 260, 560, 150
        d.polygon(PP([(cx + r * math.cos(-math.pi / 2 + j * math.pi / 5) * (1 if j % 2 == 0 else 0.45), cy + r * math.sin(-math.pi / 2 + j * math.pi / 5) * (1 if j % 2 == 0 else 0.45)) for j in range(10)], s), fill=c)
    sil(arr, badge, (210, 170, 80), (255, 200, 100), 20, 0.5)
    finish(arr, t)
    return [lambda: series(img), lambda: big(img, t, wt(11, 1), "SHERIFF:", 700, 470, 110, WHITE), lambda: big(img, t, wt(11, 4), "A HERON", 540, 700, 140, AMBER)]

def s_nobird(t, arr, img, t0):
    lt = t - t0; night(arr, t, 0.6)
    arr[:] = screen(arr, glow_img(lambda d, s: [d.ellipse(PP((x - 80, 1000, x + 80, 1100), s), fill=LAMP) for x in (300, 780)], 90, 4))
    for j, x in enumerate((200, 410, 670, 880)):
        sil(arr, lambda d, s, c, x=x, j=j: person(d, s, x, 1950, 2.0 - 0.15 * (j % 2), c), (4, 4, 6))
    finish(arr, t)
    return [lambda: series(img), lambda: big(img, t, wt(12, 6), "\"NO BIRD.\"", 540, 520, 170, RED)]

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
def s_bridge(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((40, 30, 50), (8, 8, 16))
    arr[:] = screen(arr, sharp_img(lambda d, s: d.rectangle(PP((0, 1300, W, H), s), fill=(10, 18, 30))))
    fall = ease((t - wt(13, 7)) / 0.9) if t >= wt(13, 7) else 0
    sil(arr, lambda d, s, c: silver_bridge(d, s, c, 700 * fall, 300 * fall), (12, 12, 18))
    lights = 1 - fall
    arr[:] = screen(arr, glow_img(lambda d, s: [d.ellipse(PP((x - 10, 1170, x + 10, 1190), s), fill=(255, 200, 120)) for x in range(0, W, 60)], 20, 2) * lights)
    finish(arr, t)
    return [lambda: series(img), lambda: big(img, t, wt(13, 1), "13 MONTHS LATER", 540, 420, 120, WHITE),
            lambda: big(img, t, wt(13, 8), "PART 2 IS NEXT", 540, 1700, 110, AMBER)]

def s_saw(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((30, 22, 40), (6, 6, 12))
    arr[:] = screen(arr, sharp_img(lambda d, s: d.rectangle(PP((0, 1300, W, H), s), fill=(10, 18, 30))))
    sil(arr, lambda d, s, c: silver_bridge(d, s, c), (12, 12, 18))
    arr[:] = screen(arr, glow_img(lambda d, s: [d.ellipse(PP((x - 10, 1170, x + 10, 1190), s), fill=(255, 200, 120)) for x in range(0, W, 60)], 20, 2))
    draw_moth(arr, t, 780, 705, 0.32 + 0.05 * ease(lt / 3), 0.2, ease(lt / 1.5), 0.6)
    finish(arr, t)
    return [lambda: series(img), lambda: tag(img, t, t0 + 0.2, "CLAIMED SIGHTINGS · UNVERIFIED", (70, 240), AMBER, 34)]

def s_loop(t, arr, img, t0):
    u = t - TOTAL
    out = s_hook(t, arr, img, u)
    a = 1 - ease((t - (TOTAL - 0.35)) / 0.3)
    def endtxt():
        if t < t0 + 0.2: return
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); k = eout((t - t0 - 0.2) / 0.3)
        def c(y, s, f, col):
            b = d.textbbox((0, 0), s, font=f); d.text(((W - (b[2] - b[0])) // 2, y), s, font=f, fill=col + (int(255 * k),), stroke_width=6, stroke_fill=(0, 0, 0, int(220 * k)))
        d.rounded_rectangle((40, 1540, 1040, 1850), radius=30, fill=(0, 0, 0, int(170 * k)))
        d.rectangle((530, 1580, 550, 1622), fill=(230, 215, 190, int(255 * k))); d.ellipse((533, 1556, 547, 1580), fill=(255, 190, 90, int(255 * k)))
        c(1630, "PART 2 = EPISODE 030 - FOLLOW", font(FONT_BIG, 76), AMBER)
        c(1760, "REAL STORIES. UNANSWERED QUESTIONS.", font(FONT_SMB, 40), WHITE)
        lay.putalpha(lay.split()[3].point(lambda v: int(v * a))); img.alpha_composite(lay)
    return out + [endtxt]

def ZOOM(t, a, b, lt, si):
    if si == 0: return 1.005 + 0.05 * ease(t / 5)
    if si == len(SC) - 1: return 1.005 + 0.05 * ease((t - TOTAL) / 5 + 0) if t < TOTAL else 1.005
    return 1.005 + 0.06 * ease(lt / max(1, b - a)) + 0.004 * math.sin(t * 1.3)

LOOP0 = TOTAL - 2.2
_B = [0.0, ps(1) - 0.1, wt(2, 0) - 0.15, wt(2, 7) - 0.1, ps(3) - 0.1, ps(4) - 0.1, ps(5) - 0.1, ps(6) - 0.1, ps(7) - 0.1, wt(7, 11) - 0.1, ps(8) - 0.1, ps(9) - 0.15, ps(10) - 0.15, ps(11) - 0.1, ps(12) - 0.1, ps(13) - 0.1, ps(14) - 0.1, LOOP0, TOTAL]
_F = [lambda t, a, i: s_hook(t, a, i, t), s_date, s_drive, s_tnt, s_plant, s_tall, s_eyes, s_chase, s_paper, s_name, s_map, s_question, s_crane, s_heron, s_nobird, s_bridge, s_saw, s_loop]
SC = [(_B[j], _B[j + 1], (_F[0] if j == 0 else (lambda f, t0: (lambda t, a, i: f(t, a, i, t0)))(_F[j], _B[j]))) for j in range(len(_F))]
IMPACTS = [wt(3, 5), wt(5, 3), wt(7, 17), wt(12, 6), wt(13, 7)]
