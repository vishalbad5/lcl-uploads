HL = set("ghost filmed 4 kilometres sea colour fins see-through 2016 noaa robot octopus hawaii 4,290 metres deep casper eggs dead sponges mother guard years cute creepy comment word real find every day follow metal rocks millions mining left".split())
REDW = {"dead", "mining", "left"}
CY_ = (110, 220, 255)
# ---------- ghost octopus (undescribed incirrate octopod, "Casper"), drawn in code ----------
def octo(arr, cx, cy, s, t, k=1.0, ang=0.0, tint=(225, 225, 235), glow=(120, 160, 200), spread=1.0, wrap=0.0):
    ca, sa = math.cos(ang), math.sin(ang)
    T = lambda x, y: (cx + s * (x * ca - y * sa), cy + s * (x * sa + y * ca))
    sw = lambda j, u: .18 * math.sin(t * 1.6 + j * 1.3 + u * 3) * u
    arms = []
    for j in range(8):
        a0 = math.radians(200 + j * 20) if j < 8 else 0
        side = -1 if j < 4 else 1; a0 = math.pi / 2 + side * (0.35 + 0.28 * (j % 4)) * spread
        pts = []; x, y = (-.28 + .08 * j), .05; th = a0
        for i in range(16):
            u = i / 15; pts.append((x, y, .13 * (1 - u) + .02))
            th += side * (.015 + .07 * u + wrap * .2) + sw(j, u) * .4
            x += math.cos(th) * .11; y += math.sin(th) * .11 * (1 - .35 * u)
        arms.append(pts)
    def poly(P):
        L = []; R = []
        for i in range(len(P) - 1):
            x0, y0, w = P[i]; x1, y1, _ = P[i + 1]; dx, dy = x1 - x0, y1 - y0; n = math.hypot(dx, dy) + 1e-9
            L.append(T(x0 - dy / n * w, y0 + dx / n * w)); R.append(T(x0 + dy / n * w, y0 - dx / n * w))
        L.append(T(*P[-1][:2])); return L + R[::-1]
    web = [T(*arms[j][4][:2]) for j in range(8)] + [T(.3, -.1), T(-.3, -.1)]
    br = 1 + .04 * math.sin(t * 2)
    mant = [T(.46 * math.sin(th) * br * (1 - .18 * max(0, -math.cos(th))), -.62 - .66 * math.cos(th) * br) for th in np.linspace(-math.pi, math.pi, 48)]
    add(arr, lambda d, sc: d.polygon([(x * sc, y * sc) for x, y in mant], fill=glow), 50, .35 * k)
    def body(d):
        a = int(255 * k)
        for P in arms: d.polygon(poly(P), fill=tint + (int(a * .62),))
        d.polygon(web, fill=tint + (int(a * .45),))
        d.polygon(mant, fill=tint + (int(a * .7),))
        gx, gy = T(0, -.8); q = s * .16
        d.ellipse((gx - q, gy - q * 1.3, gx + q, gy + q * 1.1), fill=(205, 190, 200, int(a * .72)))
        for ex in (-.25, .25):
            X, Y = T(ex, -.12); q = s * .085
            d.ellipse((X - q, Y - q * .8, X + q, Y + q * .8), fill=(20, 22, 30, a))
            d.ellipse((X - q * .35 + q * .2, Y - q * .5, X + q * .1, Y - q * .1), fill=(230, 240, 255, int(a * .8)))
        for P in arms:
            for i in range(2, 14, 2):
                X, Y = T(*P[i][:2]); q = s * P[i][2] * .35
                d.ellipse((X - q, Y - q, X + q, Y + q), fill=(240, 225, 230, int(a * .6)))
    over(arr, body)
    rim = mant[26:44]
    add(arr, lambda d, sc: d.line([(x * sc, y * sc) for x, y in rim], fill=(200, 230, 255), width=max(1, int(s * .02 * sc))), 4, .6 * k)
def water(arr, t, a=(4, 14, 24), b=(0, 2, 5)): arr[:] = grad(a, b, .8); snow(arr, t, .03, bright=.4)
def floor(arr, y0=1300, nod=0, col=(26, 24, 22), seed=4, lamp=1.0):
    over(arr, lambda d: d.polygon([(0, y0 + 40), (300, y0 - 10), (700, y0 + 20), (W, y0 - 20), (W, H), (0, H)], fill=col + (255,)))
    rr = np.random.default_rng(seed)
    def spk(d):
        for _ in range(500):
            x, y = rr.uniform(0, W), rr.uniform(y0, H); c = int(rr.uniform(30, 70)); d.point((x, y), fill=(c, c, c - 5, 255))
        for _ in range(nod):
            x, y = rr.uniform(-20, W + 20), rr.uniform(y0 + 20, H); r = rr.uniform(14, 34) * (.6 + .8 * (y - y0) / (H - y0))
            d.ellipse((x - r, y - r * .6, x + r, y + r * .6), fill=(16, 14, 13, 255)); d.arc((x - r, y - r * .6, x + r, y + r * .6), 200, 330, fill=(70, 62, 50, 255), width=3)
    over(arr, spk)
    add(arr, lambda d, sc: d.ellipse((140 * sc, (y0 - 200) * sc, 940 * sc, (y0 + 500) * sc), fill=(40, 60, 70)), 120, .5 * lamp)
def rov_hud(img, t, label="NOAA ROV", depth=None):
    d = ImageDraw.Draw(img); f = font(FONT_SMB, 34)
    for x0, y0, dx, dy in [(60, 140, 1, 1), (1020, 140, -1, 1), (60, 1500, 1, -1), (1020, 1500, -1, -1)]:
        d.line([(x0, y0 + 70 * dy), (x0, y0), (x0 + 70 * dx, y0)], fill=(230, 230, 220, 220), width=5)
    if int(t * 2) % 2 == 0: d.ellipse((90, 175, 120, 205), fill=(255, 50, 50, 255))
    d.text((135, 170), "REC  " + label, font=f, fill=(240, 240, 230, 255), stroke_width=3, stroke_fill=(0, 0, 0, 200))
    if depth: d.text((640, 170), depth, font=f, fill=(240, 240, 230, 255), stroke_width=3, stroke_fill=(0, 0, 0, 200))
def stalk(arr, x, ybase, h, t, eggs=1.0):
    over(arr, lambda d: d.ellipse((x - 70, ybase - 30, x + 70, ybase + 30), fill=(18, 15, 13, 255)))
    pts = [(x + 14 * math.sin(u * 2.2), ybase - h * u) for u in np.linspace(0, 1, 20)]
    over(arr, lambda d: d.line(pts, fill=(170, 160, 140, 255), width=20, joint="curve"))
    rr = np.random.default_rng(9); ex, ey = pts[13]
    def egg(d, sc):
        for _ in range(int(40 * eggs)):
            a = rr.uniform(0, 6.28); r = rr.uniform(0, 95); X, Y = ex + r * math.cos(a) * .7, ey + r * math.sin(a)
            d.ellipse(((X - 15) * sc, (Y - 22) * sc, (X + 15) * sc, (Y + 22) * sc), fill=(235, 230, 205))
    add(arr, egg, 0, .9); add(arr, egg, 14, .35)
    return ex, ey

# ---------- scenes ----------
def s_hook(t, arr, img, t0, u=None):
    u = t if u is None else u
    water(arr, u); floor(arr, 1380, 6, lamp=1.2); octo(arr, 540 - 8 * u, 1090, 330 + 8 * u, u)
    return [lambda: big(img, t, -1, "A GHOST", 280, 260), lambda: big(img, t, -1, "4 KM DOWN", 470, 170, AMBER), lambda: REC(img, t)]

def s_pale(t, arr, img, t0):
    c = [t0, wt(1, 2) - .06, wt(1, 4) - .06]; j, v = shots(t, c)
    if j == 0:
        water(arr, t, (2, 8, 14)); octo(arr, 540, 1380 - 30 * v, 900, t)
        return [lambda: big(img, t, t0 + .05, "NO COLOUR", 300, 230), lambda: REC(img, t)]
    if j == 1:
        water(arr, t); floor(arr, 1500, 4); octo(arr, 560 + 30 * v, 1000, 420, t, ang=.15, spread=1.25)
        return [lambda: big(img, t, c[1], "NO FINS", 300, 260, AMBER), lambda: REC(img, t)]
    water(arr, t, (10, 30, 50), (2, 8, 14))
    add(arr, lambda d, sc: d.ellipse((240 * sc, 500 * sc, 840 * sc, 1100 * sc), fill=(120, 170, 210)), 90, .8)
    octo(arr, 540, 1050 + 10 * v, 380, t, tint=(235, 240, 250), k=.85)
    return [lambda: big(img, t, c[2], "SEE-THROUGH", 300, 220, CYAN), lambda: tg(img, t, c[2] + .1, "NO PIGMENT CELLS · RECREATION", 1660)]

def s_rov(t, arr, img, t0):
    c = [t0, wt(2, 5) - .06, wt(2, 10) - .06]; j, v = shots(t, c)
    if j == 0:
        p = ease(v / 2); water(arr, t, (6, 22, 34)); y = 450 + 320 * p
        over(arr, lambda d: d.rounded_rectangle((330, y, 750, y + 300), 30, fill=(225, 190, 50, 255)))
        over(arr, lambda d: d.rectangle((360, y + 300, 720, y + 360), fill=(60, 60, 60, 255)))
        add(arr, lambda d, s: d.polygon([(540 * s, (y + 330) * s), (200 * s, (y + 1100) * s), (880 * s, (y + 1100) * s)], fill=(60, 120, 150)), 40, .45)
        return [lambda: big(img, t, wt(2, 1) - .1, "2016", 300, 280, AMBER), lambda: big(img, t, wt(2, 4) - .1, "NOAA ROBOT", 1440, 160), lambda: tg(img, t, t0 + .2, "ROV DEEP DISCOVERER · RECREATION", 1660)]
    water(arr, t, (8, 26, 34), (1, 4, 6)); floor(arr, 1350, 8)
    octo(arr, 560 - 15 * v, 1080, 300 + 30 * v, t)
    arr[:] = arr * .92 + np.random.default_rng(int(t * 30)).normal(0, 5, (H // 4, W // 4)).repeat(4, 0).repeat(4, 1)[..., None]
    dep = None if j == 1 else f"DEPTH {int(4100 + 190 * min(1, v / .7)):,} M"
    out = [lambda: rov_hud(img, t, "NOAA ROV", dep), lambda: tg(img, t, -1, "RECREATION OF THE FOOTAGE", 1660)]
    if j == 1: out.append(lambda: big(img, t, wt(2, 9) - .1, "OFF HAWAII", 330, 220))
    else: out.append(lambda: big(img, t, c[2], "4,290 M", 330, 280, AMBER))
    return out

def s_deep(t, arr, img, t0):
    c = [t0, wt(3, 10) - .06]; j, v = shots(t, c)
    if j == 0:
        arr[:] = grad((6, 16, 26), (0, 2, 5), 1.0); snow(arr, t, .02, bright=.3)
        p = ease(v / 1.2)
        def bars(d, sc):
            for x, dep, col in [(330, 3950, (120, 140, 150)), (750, 4290, (255, 150, 60))]:
                hh = 1000 * dep / 4400 * (p if x > 500 else 1)
                d.rectangle(((x - 110) * sc, 420 * sc, (x + 110) * sc, (420 + hh) * sc), fill=col)
        add(arr, bars, 0, .9); add(arr, lambda d, sc: d.line((80 * sc, (420 + 1000 * 4000 / 4400) * sc, 1000 * sc, (420 + 1000 * 4000 / 4400) * sc), fill=(255, 80, 60), width=max(1, int(5 * sc))), 0, .9)
        octo(arr, 750, 420 + 1000 * 4290 / 4400 * p + 60, 70, t)
        return [lambda: big(img, t, t0 + .05, "DEEPEST EVER", 270, 200, AMBER), lambda: tg(img, t, -1, "EARLIER RECORDS", 1470, (200, 200, 190), 200, 32), lambda: tg(img, t, -1, "4,000 M", 1270, (255, 120, 100), 860, 34), lambda: tg(img, t, t0 + .2, "FOR AN OCTOPUS WITHOUT FINS (NOAA, 2016)", 1660)]
    water(arr, t); floor(arr, 1420, 5); octo(arr, 540, 1120, 360 - 20 * v, t, ang=-.08)
    return [lambda: big(img, t, wt(3, 14) - .1, "CASPER", 330, 300, CYAN), lambda: REC(img, t)]

def s_eggs(t, arr, img, t0):  # middle twist: eggs on dead sponge stalks
    c = [t0, wt(4, 8) - .06, wt(4, 12) - .06]; j, v = shots(t, c)
    if j == 0:
        arr[:] = grad((20, 30, 45), (3, 5, 9), 1.0); snow(arr, t, .02, bright=.3)
        def pin(d, sc):
            d.ellipse((380 * sc, 1000 * sc, 410 * sc, 1030 * sc), fill=(255, 140, 60)); d.ellipse((650 * sc, 1180 * sc, 680 * sc, 1210 * sc), fill=(255, 140, 60))
        add(arr, lambda d, sc: [d.line(((80 + 115 * i) * sc, 500 * sc, (80 + 115 * i) * sc, 1500 * sc), fill=(30, 60, 80), width=max(1, int(2 * sc))) for i in range(9)] + [d.line((60 * sc, (500 + 125 * i) * sc, 1020 * sc, (500 + 125 * i) * sc), fill=(30, 60, 80), width=max(1, int(2 * sc))) for i in range(9)], 0, 1)
        add(arr, lambda d, sc: d.line([(395 * sc, 1015 * sc), (665 * sc, 1195 * sc)], fill=(255, 140, 60), width=max(1, int(4 * sc))), 0, .6 * ease(v / .6))
        add(arr, pin, 6, 1)
        return [lambda: big(img, t, t0 + .05, "THEN...", 300, 220), lambda: tg(img, t, t0 + .2, "PACIFIC OCEAN FLOOR, 4,000+ M", 1660), lambda: tg(img, t, -1, "HAWAII", 1040, (220, 220, 210), 340, 30), lambda: tg(img, t, -1, "PERU BASIN", 1220, (220, 220, 210), 560, 30)]
    water(arr, t, (6, 16, 24)); floor(arr, 1450, 10)
    ex, ey = stalk(arr, 560, 1470, 900, t)
    zx = 1 if j == 1 else 1.0 + .3 * ease(v)
    octo(arr, ex + 20, ey - 130, 280 * zx, t, wrap=.4, spread=.8, k=.92)
    if j == 1: return [lambda: big(img, t, c[1], "GUARDING EGGS", 300, 200, AMBER), lambda: REC(img, t)]
    return [lambda: big(img, t, c[2], "DEAD SPONGES", 300, 220, RED), lambda: tg(img, t, c[2] + .1, "EGGS LAID ON DEAD SPONGE STALKS · RECREATION", 1660)]

def s_years(t, arr, img, t0):
    v = t - t0; water(arr, t * 6, (4, 12, 20)); floor(arr, 1450, 10)
    ex, ey = stalk(arr, 560, 1470, 900, t)
    octo(arr, ex + 20, ey - 130, 330 + 20 * v, t * .3, wrap=.4, spread=.8)
    yrs = min(4, int(v * 2.5))
    return [lambda: big(img, t, wt(5, 1) - .1, "A MOTHER", 300, 200), lambda: big(img, t, wt(5, 6) - .1, "FOR YEARS?", 480, 220, AMBER),
            lambda: tg(img, t, -1, "SCIENTISTS' ESTIMATE · NOT YET MEASURED", 1660), lambda: tg(img, t, t0 + .1, f"YEAR {yrs}", 1520, (240, 240, 230), 760, 44)]

def s_q(t, arr, img, t0):
    v = t - t0; c1 = wt(6, 3) - .08
    a = np.zeros_like(arr); water(a, t, (40, 30, 20), (8, 5, 3)); b = np.zeros_like(arr); water(b, t, (40, 4, 6), (6, 0, 1))
    octo(a, 270, 1000, 190, t, tint=(250, 230, 210), glow=(255, 180, 100)); octo(b, 810, 1000, 190, t + 1, tint=(230, 200, 205), glow=(255, 40, 40))
    sp = 540 + 10 * math.sin(v * 3); arr[:] = np.where((xx < sp)[..., None], a, b); add(arr, lambda d, s: d.line([(sp * s, 0), (sp * s, H * s)], fill=(255, 255, 255), width=max(1, int(8 * s))), 18)
    return [lambda: big(img, t, t0 + .05, "CUTE", 560, 220, AMBER, x=270, mx=480), lambda: big(img, t, wt(6, 2) - .1, "CREEPY", 560, 200, RED, x=810, mx=480), lambda: big(img, t, c1, "COMMENT ONE WORD", 280, 150), lambda: REC(img, t)]

def s_follow(t, arr, img, t0):
    c = [t0, wt(7, 9) - .08, wt(7, 11) - .08]; j, v = shots(t, c)
    if j == 0: water(arr, t); floor(arr, 1400, 6); octo(arr, 520 + 40 * v, 1080, 280, t, ang=.1); return [lambda: big(img, t, t0 + .1, "ONE REAL FIND", 300, 200)]
    if j == 1: water(arr, t, (2, 10, 20)); octo(arr, 540, 1500, 950, t); return [lambda: big(img, t, c[1], "EVERY DAY", 300, 270, AMBER)]
    water(arr, t); floor(arr, 1400, 6); octo(arr, 540, 1080, 340 - 30 * v, t); return [lambda: big(img, t, c[2], "FOLLOW", 300, 330, AMBER), lambda: REC(img, t)]

def s_rocks(t, arr, img, t0):  # the payoff, part 1
    c = [t0, wt(8, 6) - .06, wt(8, 10) - .06]; j, v = shots(t, c)
    if j == 0:
        water(arr, t, (6, 16, 24)); floor(arr, 1300, 14); stalk(arr, 420 + 30 * v, 1500, 700, t, .7)
        return [lambda: big(img, t, wt(8, 2) - .1, "THOSE SPONGES", 300, 200), lambda: REC(img, t)]
    if j == 1:
        arr[:] = grad((30, 28, 26), (10, 9, 8), 1.0); floor(arr, 500 - 60 * v, 30, col=(34, 30, 26), seed=8)
        return [lambda: big(img, t, c[1], "METAL ROCKS", 300, 230, AMBER), lambda: tg(img, t, c[1] + .1, "MANGANESE NODULES · RECREATION", 1660)]
    arr[:] = grad((14, 12, 11), (4, 3, 3), 1.0); p = ease(v / 1.5)
    def rings(d, sc):
        for i in range(14, 0, -1):
            r = 34 * i * (.85 + .15 * p); g = 40 + (i % 2) * 30
            d.ellipse(((540 - r) * sc, (1000 - r * .85) * sc, (540 + r) * sc, (1000 + r * .85) * sc), fill=(g + 20, g + 10, g))
    add(arr, rings, 0, 1)
    return [lambda: big(img, t, c[2], "MILLIONS", 300, 280, AMBER), lambda: big(img, t, wt(8, 12) - .1, "OF YEARS", 480, 200), lambda: tg(img, t, c[2] + .1, "GROWS IN LAYERS AROUND A TINY SEED · RECREATION", 1660)]

def s_end(t, arr, img, t0):
    if t < TOTAL - LOOPCUT:
        c = [t0, wt(9, 6) - .06]; j, v = shots(t, c)
        if j == 0:
            water(arr, t, (6, 14, 20)); floor(arr, 1250, 20); x = 1300 - 260 * v
            over(arr, lambda d: d.rounded_rectangle((x - 380, 900, x + 260, 1340), 40, fill=(60, 58, 52, 255)))
            over(arr, lambda d: d.rectangle((x - 400, 1300, x + 280, 1400), fill=(25, 25, 25, 255)))
            add(arr, lambda d, sc: d.polygon([((x - 380) * sc, 1000 * sc), (-200 * sc, 800 * sc), (-200 * sc, 1500 * sc)], fill=(90, 120, 130)), 40, .5)
            add(arr, lambda d, sc: [d.ellipse(((x - 395) * sc, (yy - 22) * sc, (x - 351) * sc, (yy + 22) * sc), fill=(255, 240, 200)) for yy in (1010, 1180)], 10, 1)
            add(arr, lambda d, sc: d.line([(0, 1280 * sc), (W * sc, 1290 * sc)], fill=(70, 60, 50), width=max(1, int(30 * sc))), 60, .5 * min(1, v))
            return [lambda: big(img, t, wt(9, 3) - .1, "MINING", 300, 300, RED), lambda: tg(img, t, t0 + .2, "SEAFLOOR MINING TARGETS THESE NODULES · RECREATION", 1660)]
        p = ease(v / 2.0); water(arr, t); floor(arr, 1380, 6, lamp=1.2)
        octo(arr, 540 - 8 * (t - TOTAL), 1090, 330, t, k=.25 + .75 * p)
        return [lambda: big(img, t, wt(9, 9) - .1, "ALL THAT'S LEFT", 300, 170, AMBER), lambda: endtext(img, t)]
    o = s_hook(t, arr, img, 0, t - TOTAL); return o[:3] + [lambda: endtext(img, t)]

SC = build([s_hook, s_pale, s_rov, s_deep, s_eggs, s_years, s_q, s_follow, s_rocks, s_end], None)
IMPACTS = [wt(1, 1), wt(2, 1), wt(2, 10), wt(3, 14), wt(4, 8), wt(4, 14), wt(6, 0), wt(6, 2), wt(8, 6), wt(9, 3)]
