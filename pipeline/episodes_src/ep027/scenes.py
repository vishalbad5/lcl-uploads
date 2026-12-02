# ---------------- Ep 027 scenes: Flatwoods Monster - 1950s pulp-comic halftone (navy night, red pulse, flashlight beams) ----------------
WJ = json.load(open("words.json"))
def wt(i, k): return WJ[str(i)][k][0]
HL = set("ten feet tall glowing red face hood ace spades hissing seven dark west virginia 1952 fireball flatwoods farm five boys guardsman kathleen may pulsing light metallic mist noses flashlight tree something eyes claw-like hands glides alien owl comment one word run sick throats swell skeptics meteor beacon monster barn branch swore saw remembers night".split())
REDW = {"red", "hissing", "something", "glides", "swell", "sick", "alien"}
NAVY_T, NAVY_B = (8, 14, 34), (2, 4, 10)
HOODC = (62, 50, 82); FACEC = (205, 32, 24); SKIRT = (20, 54, 34); EYEC = (170, 255, 120); BEAM = (255, 236, 180)
def PP(pts, s):
    if isinstance(pts[0], (int, float, np.floating)): return [v * s for v in pts]
    return [(x * s, y * s) for x, y in pts]
DOTS = (0.5 + 0.25 * (np.cos(xx * 2 * math.pi / 9) + np.cos(yy * 2 * math.pi / 9)))[..., None]
STARS = np.zeros((H, W, 3), np.float32)
_r = np.random.default_rng(5)
for _ in range(240):
    x, y = int(_r.uniform(0, W - 3)), int(_r.uniform(0, 1100)); STARS[y:y + 3, x:x + 3] = _r.uniform(60, 200)

def finish(arr, t, tint=(1.0, 1.0, 1.0)):
    arr *= np.array(tint, np.float32)
    lum = arr.mean(2, keepdims=True) / 255
    arr *= 0.80 + 0.30 * np.clip(DOTS + lum * 0.6, 0, 1)
    arr *= 1 + 0.03 * math.sin(t * 19)

def sil(arr, fn, col, glowcol=None, blur=30, ga=0.6):
    if glowcol: arr[:] = screen(arr, glow_img(lambda d, s: fn(d, s, glowcol), blur) * ga)
    m = sharp_img(lambda d, s: fn(d, s, (255, 255, 255)))[..., :1] / 255
    arr[:] = arr * (1 - m) + m * np.array(col, np.float32)

def night(arr, t, stars=1.0, top=NAVY_T, bot=NAVY_B):
    arr[:] = grad(top, bot, 0.9)
    arr += STARS * stars * (0.8 + 0.2 * math.sin(t * 3))

def pines(d, s, t, base, n, h, col, seed):
    r = np.random.default_rng(seed)
    for i in range(n):
        x = r.uniform(-80, W + 80); hh = h * r.uniform(.6, 1.2); wd = hh * 0.32
        for j in range(4):
            y0 = base - hh * (0.25 + 0.22 * j); ww = wd * (1 - 0.2 * j)
            d.polygon(PP([(x, y0 - hh * 0.32), (x - ww, y0 + 30), (x + ww, y0 + 30)], s), fill=col)
        d.rectangle(PP((x - wd * 0.06, base - hh * 0.25, x + wd * 0.06, base), s), fill=col)

def hill(d, s, y0, col, amp=90, ph=0.0):
    pts = [(x, y0 - amp * math.sin(math.pi * x / W + ph)) for x in range(-20, W + 41, 40)] + [(W + 40, H + 10), (-20, H + 10)]
    d.polygon(PP(pts, s), fill=col)

def monster(d, s, x, y, sc, part, sway=0.0):
    # part: 'hood', 'face', 'skirt', 'all'(silhouette)
    def S(pts): return [((x + px * sc) * s, (y + py * sc) * s) for px, py in pts]
    if part in ("skirt", "all"):
        d.polygon(S([(-150, -760), (150, -760), (330 + sway, 0), (-330 + sway, 0)]), fill=SKIRT if part == "skirt" else (255, 255, 255))
        for k in (-1, 1):
            d.polygon(S([(k * 140, -760), (k * 190, -740), (k * 250, -560), (k * 300, -470), (k * 285, -455), (k * 230, -520)]), fill=SKIRT if part == "skirt" else (255, 255, 255))
    if part in ("hood", "all"):
        pts = [(0, -1560)]
        for q in np.linspace(0, 1, 14):
            pts.append((330 * math.sin(q * math.pi * 0.62) + 40 * q, -1560 + 560 * q))
        pts += [(340, -930), (300, -850), (200, -800), (110, -820), (0, -760)]
        pts = pts + [(-px, py) for px, py in reversed(pts[1:-1])]
        d.polygon(S(pts), fill=HOODC if part == "hood" else (255, 255, 255))
    if part in ("face", "all"):
        d.ellipse(S([(-140, -1250), (140, -950)]), fill=FACEC if part == "face" else (255, 255, 255))

def draw_monster(arr, t, x, y, sc, eyek=1.0, sway=0.0, rim=1.0):
    arr[:] = screen(arr, glow_img(lambda d, s: monster(d, s, x, y, sc, "all"), 50, 4) * np.array((150, 70, 110), np.float32) / 255 * rim)
    rim = sharp_img(lambda d, s: monster(d, s, x, y - 8 * sc, sc * 1.03, "hood"))
    ra = (rim.max(2, keepdims=True) > 0)
    arr[:] = arr * (1 - ra) + ra * np.array((190, 120, 150), np.float32)
    for part in ("skirt", "hood"):
        m = sharp_img(lambda d, s, p=part: monster(d, s, x, y, sc, p, sway))
        a = m[..., 3:4] / 255 if m.shape[2] == 4 else (m.max(2, keepdims=True) > 0)
        arr[:] = arr * (1 - a) + m[..., :3] * a
    puls = 0.85 + 0.15 * math.sin(t * 7)
    arr[:] = screen(arr, glow_img(lambda d, s: monster(d, s, x, y, sc, "face"), 40, 4) * 0.9 * puls)
    m = sharp_img(lambda d, s: monster(d, s, x, y, sc, "face")); a = (m.max(2, keepdims=True) > 0)
    arr[:] = arr * (1 - a) + m[..., :3] * a * puls
    for ex in (-60, 60):
        cx, cy = x + ex * sc, y - 1110 * sc; r = 26 * sc
        arr[:] = screen(arr, glow_img(lambda d, s, cx=cx, cy=cy, r=r: d.ellipse(PP((cx - r * 3, cy - r * 3, cx + r * 3, cy + r * 3), s), fill=(255, 150, 40)), 26, 4) * 1.2 * eyek)
        arr[:] = screen(arr, sharp_img(lambda d, s, cx=cx, cy=cy, r=r: d.ellipse(PP((cx - r, cy - r * 0.8, cx + r, cy + r * 0.8), s), fill=EYEC)) * eyek)

def beam(arr, x0, y0, x1, y1, w=260, k=1.0):
    ang = math.atan2(y1 - y0, x1 - x0); nx, ny = -math.sin(ang), math.cos(ang)
    pts = [(x0, y0), (x1 + nx * w, y1 + ny * w), (x1 - nx * w, y1 - ny * w)]
    arr[:] = screen(arr, glow_img(lambda d, s: d.polygon(PP(pts, s), fill=BEAM), 40, 4) * 0.45 * k)
    arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(PP((x1 - w, y1 - w, x1 + w, y1 + w), s), fill=BEAM), 60, 4) * 0.35 * k)

def person(d, s, x, y, sc, col, step=0.0):
    def S(pts): return [((x + px * sc) * s, (y + py * sc) * s) for px, py in pts]
    d.ellipse(S([(-40, -430), (40, -350)]), fill=col)
    d.polygon(S([(-60, -350), (60, -350), (70, -170), (-70, -170)]), fill=col)
    for k in (-1, 1):
        d.polygon(S([(k * 15, -175), (k * 50, -175), (k * 40 + 60 * step * k, 0), (k * 5 + 60 * step * k, 0)]), fill=col)

def owl(d, s, x, y, sc, col, face=None):
    def S(pts): return [((x + px * sc) * s, (y + py * sc) * s) for px, py in pts]
    d.ellipse(S([(-170, -420), (170, 120)]), fill=col)
    d.polygon(S([(-150, 60), (150, 60), (60, 200), (-60, 200)]), fill=col)
    if face:
        d.polygon(S([(0, -300), (60, -420), (150, -390), (150, -200), (60, -80), (0, -60), (-60, -80), (-150, -200), (-150, -390), (-60, -420)]), fill=face)

def big(img, t, t0, text, x, y, size, col, rot=0, t1=None):
    if t < t0 or (t1 is not None and t > t1): return
    k = eout((t - t0) / 0.15); sc = 1.5 - 0.5 * k
    f = font(FONT_BIG, size); b = f.getbbox(text); lay = Image.new("RGBA", (b[2] + 40, b[3] + 40), (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((20, 10), text, font=f, fill=col + (255,), stroke_width=6, stroke_fill=(0, 0, 0, 230))
    lay = lay.resize((int(lay.width * sc), int(lay.height * sc))).rotate(rot, Image.BILINEAR, expand=True)
    lay.putalpha(lay.split()[3].point(lambda v: int(v * min(1, k * 1.4))))
    img.alpha_composite(lay, (int(x - lay.width / 2), int(y - lay.height / 2)))

def forest_bg(arr, t, redk=0.0, stars=1.0):
    night(arr, t, stars)
    if redk > 0:
        arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(PP((240, 820, 840, 1420), s), fill=(255, 40, 30)), 120, 8) * redk)
    arr[:] = screen(arr, glow_img(lambda d, s: pines(d, s, t, 1350, 16, 520, (14, 26, 30), 4), 3, 2))

MX, MY, MS = 540, 1700, 0.98
def s_hook(t, arr, img, u):
    forest_bg(arr, u, 0.35 + 0.15 * math.sin(u * 6))
    beam(arr, 100, H + 80, 540, 900, 300, 0.9)
    draw_monster(arr, u, MX + 6 * math.sin(u * 0.7), MY, MS, sway=12 * math.sin(u * 1.4))
    sil(arr, lambda d, s, c: pines(d, s, u, 2000, 4, 900, c, 12), (2, 3, 6))
    finish(arr, u)
    out = [lambda: tag(img, 1, 0, "ALIEN ENCOUNTERS #1", (70, 110), AMBER, 38)]
    if u >= -0.01:
        out.append(lambda: label(img, t, 0.0, "THE FLATWOODS MONSTER", 150, 92, WHITE, "WEST VIRGINIA  ·  RECREATION", AMBER))
        def ruler():
            if t < wt(0, 0) - 0.05 or t > wt(0, 7) - 0.1: return
            d = ImageDraw.Draw(img); k = ease((t - wt(0, 0) + 0.05) / 0.5); y0 = 1700; y1 = 1700 - int(1560 * MS * k)
            d.line((940, y0, 940, y1), fill=AMBER + (255,), width=8)
            for j in range(11):
                yy_ = 1700 - int(1560 * MS * j / 10)
                if yy_ >= y1: d.line((915, yy_, 965, yy_), fill=AMBER + (255,), width=6)
            big(img, t, wt(0, 1), "10 FT", 930, 760, 120, AMBER)
        out.append(ruler)
    return out

def s_spade(t, arr, img, t0):
    lt = t - t0; forest_bg(arr, t, 0.4)
    sc = 1.45 + 0.12 * lt
    draw_monster(arr, t, 540, 1700 + 1700 * (sc - 1.2), sc)
    finish(arr, t)
    def spade():
        if t < wt(0, 12) - 0.05: return
        f = font(FONT_SMB, 300); d = ImageDraw.Draw(img); k = eout((t - wt(0, 12)) / 0.25)
        d.text((720, 1250), "♠", font=font("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 260), fill=(245, 245, 240, int(230 * k)), stroke_width=4, stroke_fill=(0, 0, 0, 255))
    return [spade, lambda: big(img, t, wt(0, 12), "ACE OF SPADES", 540, 330, 130, WHITE, -3)]

def s_hiss(t, arr, img, t0):
    lt = t - t0; forest_bg(arr, t, 0.5)
    draw_monster(arr, t, 560 + 10 * lt, 1250, 0.45)
    for j in range(7):
        sil(arr, lambda d, s, c, j=j: person(d, s, 90 + j * 150 + 6 * math.sin(t * 2 + j), 1980, 1.15 - 0.08 * (j % 2), c), (3, 3, 6), (60, 50, 90), 20, 0.4)
    finish(arr, t)
    th = wt(1, 3)
    return [lambda: big(img, t, th, "HISSSS", 540, 560, 150, (255, 70, 60), -5), lambda: big(img, t, wt(1, 5), "7 PEOPLE", 540, 1520, 120, AMBER)]

def town(arr, t, x0=0):
    def houses(d, s, c):
        for j in range(8):
            x = x0 + j * 160; h_ = 140 + (j * 37) % 70
            d.rectangle(PP((x, 1500 - h_, x + 120, 1500), s), fill=c); d.polygon(PP([(x - 15, 1500 - h_), (x + 60, 1500 - h_ - 80), (x + 135, 1500 - h_)], s), fill=c)
    sil(arr, lambda d, s, c: hill(d, s, 1250, c, 160), (10, 18, 22))
    sil(arr, houses, (6, 8, 14))
    def wins(d, s):
        for j in range(8):
            x = x0 + j * 160; h_ = 140 + (j * 37) % 70
            if j % 3 != 1: d.rectangle(PP((x + 40, 1500 - h_ + 50, x + 80, 1500 - h_ + 90), s), fill=(255, 190, 90))
    arr[:] = screen(arr, glow_img(wins, 12, 4) * 0.8); arr[:] = screen(arr, sharp_img(wins) * 0.8)
    sil(arr, lambda d, s, c: d.rectangle(PP((0, 1500, W, H), s), fill=c), (4, 6, 10))

def s_date(t, arr, img, t0):
    lt = t - t0; night(arr, t); town(arr, t, 20 - 30 * lt); finish(arr, t)
    return [lambda: label(img, t, t0 + 0.05, "SEPT 12, 1952", 300, 140, AMBER, "FLATWOODS, WEST VIRGINIA", WHITE)]

def fireball(arr, x, y, k=1.0, tail=(380, -260)):
    def tl(d, s):
        for q in np.linspace(0, 1, 16):
            r = 60 * (1 - q) + 6; d.ellipse(PP((x + tail[0] * q - r, y + tail[1] * q - r, x + tail[0] * q + r, y + tail[1] * q + r), s), fill=(255, 140, 50))
    arr[:] = screen(arr, glow_img(tl, 40, 4) * k)
    arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(PP((x - 45, y - 45, x + 45, y + 45), s), fill=(255, 240, 200)), 10, 2) * k)

def s_fire(t, arr, img, t0):
    lt = t - t0; night(arr, t); p = lt / max(0.5, wt(3, 10) - t0)
    town(arr, t, -10 - 30 * lt)
    fireball(arr, 1100 - 900 * p, 250 + 700 * p)
    finish(arr, t)
    return [lambda: big(img, t, wt(3, 1), "FIREBALL", 540, 420, 160, (255, 150, 60), -4)]

def s_land(t, arr, img, t0):
    lt = t - t0; night(arr, t)
    k = max(0, 1 - lt / 1.5)
    arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(PP((300, 980, 780, 1320), s), fill=(255, 120, 50)), 90, 8) * (0.4 + 1.2 * k))
    sil(arr, lambda d, s, c: hill(d, s, 1250, c, 260), (8, 16, 18))
    sil(arr, lambda d, s, c: pines(d, s, t, 1200, 6, 300, c, 8), (6, 12, 14))
    finish(arr, t)
    return [lambda: tag(img, t, t0 + 0.1, "IT CAME DOWN ON A HILLTOP FARM", (70, 240), AMBER, 38)]

def s_climb(t, arr, img, t0):
    lt = t - t0; forest_bg(arr, t, 0.2)
    sil(arr, lambda d, s, c: hill(d, s, 1900, c, 420, -0.3), (6, 12, 14))
    for j in range(7):
        x = 120 + j * 120 + 40 * lt; y = 1840 - (x - 100) * 0.42
        sil(arr, lambda d, s, c, x=x, y=y, j=j: person(d, s, x, y, 0.55 if j != 6 else 0.62, c, math.sin(t * 6 + j)), (2, 2, 4))
    beam(arr, 820 + 40 * lt, 1440 - 120, 980, 900, 140, 0.6)
    finish(arr, t)
    return [lambda: tag(img, t, t0 + 0.1, "5 BOYS · A GUARDSMAN · KATHLEEN MAY", (70, 240), AMBER, 36)]

def s_red(t, arr, img, t0):
    lt = t - t0; puls = 0.5 + 0.5 * math.sin(t * 8)
    forest_bg(arr, t, 0.9 * puls + 0.2)
    sil(arr, lambda d, s, c: pines(d, s, t, 2000, 5, 1000, c, 30), (2, 3, 6))
    finish(arr, t)
    return [lambda: big(img, t, wt(5, 2), "RED LIGHT", 540, 420, 150, (255, 70, 60))]

def s_mist(t, arr, img, t0):
    lt = t - t0; forest_bg(arr, t, 0.3)
    r = np.random.default_rng(3)
    def fog(d, s):
        for j in range(14):
            x = (r.uniform(-200, W) + 120 * lt) % (W + 300) - 150; y = r.uniform(900, 1900)
            d.ellipse(PP((x - 260, y - 90, x + 260, y + 90), s), fill=(120, 170, 120))
    arr[:] = screen(arr, glow_img(fog, 60, 8) * 0.55)
    finish(arr, t)
    return [lambda: big(img, t, wt(5, 6), "METALLIC MIST", 540, 460, 130, (170, 255, 150), 3), lambda: tag(img, t, t0 + 0.1, "WITNESSES SAID IT BURNED THEIR NOSES", (70, 240), WHITE, 34)]

def tree(d, s, c):
    d.polygon(PP([(470, H), (530, 300), (590, 300), (660, H)], s), fill=c)
    d.polygon(PP([(560, 820), (900, 700), (905, 720), (580, 860)], s), fill=c)
    d.polygon(PP([(540, 600), (220, 480), (215, 500), (535, 640)], s), fill=c)

def s_flash(t, arr, img, t0):
    lt = t - t0; forest_bg(arr, t, 0.25)
    sil(arr, tree, (10, 12, 16))
    yb = 1700 - 1000 * ease(lt / 2.6)
    beam(arr, 200, H + 60, 560, yb, 180, 1.0)
    finish(arr, t)
    return []

def s_reveal(t, arr, img, t0):
    lt = t - t0; forest_bg(arr, t, 0.5)
    sil(arr, tree, (10, 12, 16))
    beam(arr, 200, H + 60, 560, 700, 260, 1.0)
    draw_monster(arr, t, 600, 1500, 0.75 + 0.05 * lt, eyek=min(1, max(0, (t - wt(7, 1)) / 0.2)))
    finish(arr, t)
    return [lambda: big(img, t, wt(7, 1), "SOMETHING", 540, 1520, 150, (255, 70, 60), -3)]

def s_eyes(t, arr, img, t0):
    lt = t - t0; forest_bg(arr, t, 0.6)
    sc = 1.3 + 0.35 * ease(lt / 5)
    draw_monster(arr, t, 540, 1150 + 1150 * sc, sc, sway=15 * math.sin(t * 2))
    finish(arr, t)
    return [lambda: big(img, t, wt(8, 1), "GLOWING EYES", 540, 330, 120, (170, 255, 150), -3),
            lambda: big(img, t, wt(8, 3), "CLAWS", 540, 1450, 140, WHITE, 4), lambda: big(img, t, wt(8, 6), "IT GLIDES", 540, 1600, 140, (255, 70, 60), -3)]

def s_question(t, arr, img, t0):
    lt = t - t0
    L_ = grad((10, 30, 20), (2, 6, 4), 1); R_ = grad((40, 30, 18), (8, 6, 3), 1)
    m = (xx < 540 + 30 * math.sin(lt * 2))[..., None]
    arr[:] = np.where(m, L_, R_)
    draw_monster(arr, t, 270, 1350, 0.55)
    sil(arr, lambda d, s, c: owl(d, s, 810, 1150, 1.3, c), (70, 55, 40), (255, 180, 90), 30, 0.5)
    arr[:] = screen(arr, sharp_img(lambda d, s: owl(d, s, 810, 1150, 1.3, (0, 0, 0), (230, 215, 190))) * 0.9)
    finish(arr, t)
    return [lambda: big(img, t, wt(9, 0), "ALIEN?", 270, 330, 150, (170, 255, 150)), lambda: big(img, t, wt(9, 2), "OWL?", 810, 330, 150, AMBER),
            lambda: big(img, t, wt(9, 3), "COMMENT ONE WORD", 540, 1580, 100, WHITE)]

def s_run(t, arr, img, t0):
    lt = t - t0; forest_bg(arr, t, 0.7 + 0.3 * math.sin(t * 9))
    for j in range(7):
        x = 1000 - j * 130 - 260 * lt
        sil(arr, lambda d, s, c, x=x, j=j: person(d, s, x % (W + 200) - 100, 1880 - (j % 2) * 40, 0.95, c, math.sin(t * 14 + j)), (2, 2, 4))
    finish(arr, t, (1.15, 0.85, 0.85))
    return [lambda: big(img, t, wt(10, 1), "RUN", 540, 520, 200, WHITE, -4), lambda: tag(img, t, wt(10, 2), "LATER: NAUSEA, SWOLLEN THROATS (REPORTED)", (70, 240), AMBER, 34)]

def s_skeptic(t, arr, img, t0):
    lt = t - t0; night(arr, t)
    fireball(arr, 900 - 300 * lt / 5, 300 + 200 * lt / 5, 0.8, (300, -200))
    tb = wt(11, 9)
    if t > tb - 0.1:
        on = 1.0 if (t * 2) % 1 < 0.5 else 0.15
        arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(PP((220, 1000, 300, 1080), s), fill=(255, 40, 30)), 30, 4) * on * 1.5)
        sil(arr, lambda d, s, c: (d.rectangle(PP((250, 1060, 270, 1500), s), fill=c), d.polygon(PP([(180, 1500), (260, 1060), (340, 1500)], s), outline=c, width=max(1, int(6 * s)))), (20, 24, 30))
    sil(arr, lambda d, s, c: hill(d, s, 1500, c, 100), (6, 10, 14))
    finish(arr, t)
    return [lambda: tag(img, t, t0 + 0.1, "WHAT SKEPTICS SAY", (70, 240), WHITE, 38), lambda: big(img, t, wt(11, 6), "METEOR?", 700, 620, 130, (255, 150, 60)),
            lambda: big(img, t, tb, "AIRCRAFT BEACON?", 540, 1640, 110, (255, 90, 80))]

def s_owl(t, arr, img, t0):
    lt = t - t0; forest_bg(arr, t, 0.3)
    sil(arr, lambda d, s, c: d.polygon(PP([(-50, 1300), (1130, 1180), (1130, 1230), (-50, 1350)], s), fill=c), (12, 10, 8))
    sc = 1.3 + 0.08 * lt
    sil(arr, lambda d, s, c: owl(d, s, 540, 1230 - 120 * sc, sc, c), (80, 62, 44), (255, 180, 90), 30, 0.4)
    arr[:] = screen(arr, sharp_img(lambda d, s: owl(d, s, 540, 1230 - 120 * sc, sc, (0, 0, 0), (235, 220, 195))) * 0.95)
    for ex in (-60, 60):
        cx, cy = 540 + ex * sc, 1230 - 120 * sc - 250 * sc
        sil(arr, lambda d, s, c, cx=cx, cy=cy: d.ellipse(PP((cx - 18 * sc, cy - 18 * sc, cx + 18 * sc, cy + 18 * sc), s), fill=c), (10, 8, 6))
    finish(arr, t)
    return [lambda: big(img, t, wt(12, 4), "A BARN OWL?", 540, 330, 150, AMBER), lambda: tag(img, t, t0 + 0.1, "SKEPTIC JOE NICKELL'S THEORY", (70, 240), WHITE, 36)]

def s_seven(t, arr, img, t0):
    lt = t - t0; forest_bg(arr, t, 0.45)
    draw_monster(arr, t, 540, 1150, 0.35, eyek=0.8)
    for j in range(7):
        sil(arr, lambda d, s, c, j=j: person(d, s, 90 + j * 150, 1960, 1.25, c), (2, 2, 4), (255, 120, 60), 24, 0.35)
    finish(arr, t)
    return [lambda: big(img, t, wt(13, 1), "7 WITNESSES", 540, 420, 160, AMBER)]

def s_today(t, arr, img, t0):
    lt = t - t0; night(arr, t); town(arr, t, -40 + 20 * lt)
    draw_monster(arr, t, 880, 1330, 0.22, eyek=0.9 * ease(lt / 1.5))
    finish(arr, t)
    return [lambda: tag(img, t, t0 + 0.1, "BRAXTON COUNTY NOW HAS A MONSTER MUSEUM", (70, 240), AMBER, 34)]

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
        c(1630, "FOLLOW FOR EPISODE 028", font(FONT_BIG, 84), AMBER)
        c(1760, "REAL STORIES. UNANSWERED QUESTIONS.", font(FONT_SMB, 40), WHITE)
        lay.putalpha(lay.split()[3].point(lambda v: int(v * a))); img.alpha_composite(lay)
    return out + [endtxt]

def ZOOM(t, a, b, lt, si):
    if si == 0: return 1.005 + 0.05 * ease(t / 5)
    if si == len(SC) - 1: return 1.005 + 0.03 * (1 - ease((t - a) / (b - a)))
    return 1.005 + 0.06 * ease(lt / max(1, b - a)) + 0.004 * math.sin(t * 1.3)

LOOP0 = TOTAL - 2.2
_B = [0.0, wt(0, 7) - 0.1, ps(1) - 0.1, ps(2) - 0.1, ps(3) - 0.1, wt(3, 9) - 0.1, ps(4) - 0.1, ps(5) - 0.1, wt(5, 4) - 0.1, ps(6) - 0.1, ps(7) - 0.1, ps(8) - 0.1, ps(9) - 0.15, ps(10) - 0.15, ps(11) - 0.1, ps(12) - 0.1, ps(13) - 0.1, ps(14) - 0.1, LOOP0, TOTAL]
_F = [lambda t, a, i: s_hook(t, a, i, t), s_spade, s_hiss, s_date, s_fire, s_land, s_climb, s_red, s_mist, s_flash, s_reveal, s_eyes, s_question, s_run, s_skeptic, s_owl, s_seven, s_today, s_loop]
SC = [(_B[j], _B[j + 1], (_F[0] if j == 0 else (lambda f, t0: (lambda t, a, i: f(t, a, i, t0)))(_F[j], _B[j]))) for j in range(len(_F))]
IMPACTS = [wt(1, 3), wt(3, 10), wt(7, 1), wt(9, 2), wt(12, 5)]
