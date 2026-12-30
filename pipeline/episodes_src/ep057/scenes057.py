HL = set("nasa photographed black object orbiting earth 1998 endeavour space station cameras drifting internet photos knight alien probe 13,000 years silent watching junk comment follow twist jerry ross thermal blanket spacewalk".split())
REDW = {"knight", "alien", "watching"}

_r = np.random.default_rng(57)
SX = _r.uniform(0, 1080, 420); SY = _r.uniform(0, 1920, 420); SB = _r.uniform(.25, 1, 420); SP = _r.uniform(0, 6.3, 420)
def space(arr, t, dx=0, dy=0, k=1.0):
    arr[:] = grad((3, 4, 10), (0, 0, 2), .9)
    def st(d, s):
        for x, y, b, p in zip(SX, SY, SB, SP):
            xx = (x + dx) % 1080; yy = (y + dy) % 1920; c = int(255 * b * k * (.75 + .25 * math.sin(t * 2 + p)))
            r = 1.2 + 1.6 * b
            d.ellipse(((xx - r) * s, (yy - r) * s, (xx + r) * s, (yy + r) * s), fill=(c, c, min(255, c + 20)))
    add(arr, st, 0, 1); add(arr, st, 3, .5)

def limb(arr, t, cy=2250, R=1400, lon=-40):
    earth(arr, 540, cy, R, lon + 2 * t, 10)

def objpts(cx, cy, sc, t, seed=3):
    rr = np.random.default_rng(seed); A = rr.uniform(.15, .45, 5); F = rr.uniform(0, 6.3, 5)
    out = []
    for i in range(36):
        th = i / 36 * 2 * math.pi
        r = 1 + sum(A[k] * math.sin((k + 2) * th + F[k] + .25 * t * (k % 2 * 2 - 1)) for k in range(5)) * .5
        rx = r * math.cos(th + .35 * t) * 1.55; ry = r * math.sin(th + .35 * t) * .8 * (0.75 + .25 * math.cos(.5 * t))
        out.append((cx + rx * 150 * sc, cy + ry * 150 * sc))
    return out

def obj(arr, cx, cy, sc, t, glow=None, k=1.0):
    P = objpts(cx, cy, sc, t)
    if glow: add(arr, lambda d, s: d.polygon([(x * s, y * s) for x, y in P], fill=glow), 40, .9 * k)
    over(arr, lambda d: d.polygon(P, fill=(16, 16, 20, int(255 * k))))
    over(arr, lambda d: d.polygon([(cx + (x - cx) * .6 + 10 * sc, cy + (y - cy) * .5 - 12 * sc) for x, y in P], fill=(34, 33, 38, int(255 * k))))
    add(arr, lambda d, s: d.line([(x * s, y * s) for x, y in P + P[:1]], fill=(95, 100, 120), width=max(1, int(4 * sc * s))), 0, .9 * k)
    lit = P[3:14]
    add(arr, lambda d, s: d.line([(x * s, y * s) for x, y in lit], fill=(210, 205, 190), width=max(1, int(7 * sc * s))), 0, .8 * k)
    add(arr, lambda d, s: d.line([(x * s, y * s) for x, y in lit], fill=(170, 190, 220), width=max(1, int(12 * sc * s))), 14, .5 * k)

def shuttle(arr, x, y, sc=1.0, k=1.0):
    def f(d):
        d.polygon([(x - 260 * sc, y), (x + 200 * sc, y - 40 * sc), (x + 300 * sc, y), (x + 200 * sc, y + 40 * sc)], fill=(225, 225, 220, int(255 * k)))
        d.polygon([(x - 140 * sc, y), (x + 120 * sc, y - 170 * sc), (x + 160 * sc, y - 170 * sc), (x + 120 * sc, y)], fill=(200, 200, 198, int(255 * k)))
        d.polygon([(x - 140 * sc, y), (x + 120 * sc, y + 170 * sc), (x + 160 * sc, y + 170 * sc), (x + 120 * sc, y)], fill=(200, 200, 198, int(255 * k)))
        d.polygon([(x + 200 * sc, y - 40 * sc), (x + 300 * sc, y), (x + 200 * sc, y + 40 * sc)], fill=(40, 40, 44, int(255 * k)))
        d.rectangle((x - 200 * sc, y - 18 * sc, x + 120 * sc, y + 18 * sc), fill=(150, 150, 145, int(255 * k)))
    over(arr, f)

def station(arr, x, y, sc=1.0):
    def f(d):
        d.rounded_rectangle((x - 300 * sc, y - 55 * sc, x - 20 * sc, y + 55 * sc), radius=int(20 * sc), fill=(200, 200, 195, 255))
        d.rounded_rectangle((x - 20 * sc, y - 70 * sc, x + 160 * sc, y + 70 * sc), radius=int(30 * sc), fill=(225, 225, 220, 255))
        for s0 in (-1, 1):
            d.rectangle((x - 230 * sc, y + s0 * 70 * sc - (0 if s0 > 0 else 160 * sc), x - 90 * sc, y + s0 * 70 * sc + (160 * sc if s0 > 0 else 0)), fill=(60, 50, 120, 255))
    over(arr, f)
    add(arr, lambda d, s: d.line([((x - 300) * s * 1, y * s), ((x + 160 * sc) * s, y * s)], fill=(255, 230, 190), width=max(1, int(4 * s))), 10, .3)

def viewfinder(arr, k=1.0):
    def f(d, s):
        for (x, y, a, b) in [(120, 380, 1, 1), (960, 380, -1, 1), (120, 1540, 1, -1), (960, 1540, -1, -1)]:
            d.line([(x * s, y * s), ((x + 90 * a) * s, y * s)], fill=(230, 230, 220), width=max(1, int(6 * s)))
            d.line([(x * s, y * s), (x * s, (y + 90 * b) * s)], fill=(230, 230, 220), width=max(1, int(6 * s)))
        d.line([(510 * s, 960 * s), (570 * s, 960 * s)], fill=(230, 230, 220), width=max(1, int(3 * s)))
        d.line([(540 * s, 930 * s), (540 * s, 990 * s)], fill=(230, 230, 220), width=max(1, int(3 * s)))
    add(arr, f, 0, .8 * k)

def astro(arr, x, y, sc, t):
    def f(d):
        c = (235, 235, 230, 255)
        d.ellipse((x - 45 * sc, y - 150 * sc, x + 45 * sc, y - 60 * sc), fill=c)
        d.ellipse((x - 28 * sc, y - 130 * sc, x + 28 * sc, y - 85 * sc), fill=(200, 150, 60, 255))
        d.rounded_rectangle((x - 60 * sc, y - 65 * sc, x + 60 * sc, y + 70 * sc), radius=int(25 * sc), fill=c)
        a = .5 * math.sin(t * 1.4)
        d.line([(x + 55 * sc, y - 40 * sc), (x + (150 + 30 * a) * sc, y - (90 + 40 * a) * sc)], fill=c, width=int(34 * sc))
        d.line([(x - 55 * sc, y - 40 * sc), (x - 130 * sc, y + 30 * sc)], fill=c, width=int(34 * sc))
        d.line([(x - 30 * sc, y + 60 * sc), (x - 50 * sc, y + 190 * sc)], fill=c, width=int(38 * sc))
        d.line([(x + 30 * sc, y + 60 * sc), (x + 60 * sc, y + 185 * sc)], fill=c, width=int(38 * sc))
    over(arr, f)

def s_hook(t, arr, img, t0, u=None):
    u = t if u is None else u
    space(arr, u, -6 * u); limb(arr, u); obj(arr, 540, 900 - 6 * u, 1.9 + .02 * u, u + 1)
    return [lambda: big(img, t, -1, "NASA PHOTO", 260, 170, AMBER), lambda: big(img, t, -1, "BLACK OBJECT", 1560, 200, WHITE), lambda: REC(img, t)]

def s_shuttle(t, arr, img, t0):
    c = [t0, ps(2) - .06, wt(2, 7) - .06]; j, v = shots(t, c)
    space(arr, t, -10 * t)
    if j == 0:
        limb(arr, t, 2500, 1200, -60); shuttle(arr, 600 - 25 * v, 820 + 10 * v, 1.2)
        return [lambda: big(img, t, wt(1, 0) - .1, "DECEMBER 1998", 300, 190, AMBER), lambda: tg(img, t, t0 + .2, "SPACE SHUTTLE ENDEAVOUR · STS-88", 1620, CYAN, 70, 34)]
    if j == 1:
        limb(arr, t, 2700, 1400, -50); shuttle(arr, 700 + 30 * v, 1050, .8); station(arr, 330 - 20 * v, 700, 1.0)
        return [lambda: big(img, t, -1, "ENDEAVOUR", 300, 170, WHITE)]
    limb(arr, t, 3000, 1700, -45); station(arr, 560 + 20 * v, 860, 1.7)
    return [lambda: big(img, t, -1, "SPACE STATION", 300, 170, AMBER), lambda: tg(img, t, t0 + .1, "FIRST ASSEMBLY MISSION", 1620, CYAN, 70, 34)]

def s_camera(t, arr, img, t0):
    v = t - t0; space(arr, t, -20 * v); limb(arr, t, 2300, 1300, -30)
    obj(arr, 900 - 170 * v, 980 + 40 * v, 1.0, t); viewfinder(arr)
    fl = max(0, 1 - (t - wt(3, 2)) / .2) if t > wt(3, 2) else 0; arr[:] = arr + fl * 150
    return [lambda: big(img, t, wt(3, 2) - .1, "CREW CAMERAS", 260, 170, AMBER), lambda: tg(img, t, t0 + .1, "REC  ●  CREW PHOTO · DEC 1998", 1600, (230, 230, 220), 70, 34), lambda: REC(img, t)]

def s_internet(t, arr, img, t0):
    v = t - t0; arr[:] = grad((6, 8, 16), (2, 2, 6), .9); n = int(min(12, 1 + 14 * v / 1.6))
    def boxes(d):
        for i in range(n):
            x = 90 + (i % 3) * 310; y = 380 + (i // 3) * 300 + 30 * math.sin(i * 2.1 + v)
            d.rounded_rectangle((x, y, x + 280, y + 260), radius=18, fill=(26, 28, 38, 255), outline=(90, 100, 130, 255), width=3)
            d.rectangle((x + 20, y + 20, x + 260, y + 170), fill=(4, 4, 10, 255))
            d.rectangle((x + 20, y + 190, x + 200, y + 206), fill=(120, 130, 150, 255)); d.rectangle((x + 20, y + 220, x + 150, y + 234), fill=(80, 90, 110, 255))
    over(arr, boxes)
    for i in range(n):
        x = 90 + (i % 3) * 310; y = 380 + (i // 3) * 300 + 30 * math.sin(i * 2.1 + v)
        obj(arr, x + 140, y + 95, .25, t + i)
    return [lambda: big(img, t, wt(4, 2) - .1, "THE INTERNET", 230, 180, AMBER)]

def s_knight(t, arr, img, t0):
    c = [t0, ps(6) - .06, wt(6, 8) - .06, ps(7) - .06]; j, v = shots(t, c)
    space(arr, t, -4 * t)
    if j == 0:
        limb(arr, t, 2700, 1300, 20); obj(arr, 540, 860, 2.4 + .1 * v, t, (200, 30, 30), .95)
        return [lambda: big(img, t, wt(5, 4) - .1, "BLACK KNIGHT", 300, 220, RED), lambda: tg(img, t, t0 + .1, "SOME BELIEVE", 1620, (220, 220, 210), 70, 36)]
    if j == 1:
        earth(arr, 540, 960, 300, 2 * t, 15)
        a = t * .9
        add(arr, lambda d, s: d.ellipse((90 * s, 820 * s, 990 * s, 1100 * s), outline=(255, 70, 60), width=max(1, int(4 * s))), 6, .7)
        ox, oy = 540 + 450 * math.cos(a), 960 + 140 * math.sin(a); obj(arr, ox, oy, .35, t, (200, 30, 30))
        return [lambda: big(img, t, -1, "ALIEN PROBE?", 300, 180, RED), lambda: tg(img, t, t0 + .1, "CLAIMED · NO EVIDENCE", 1620, (220, 220, 210), 70, 36)]
    if j == 2:
        earth(arr, 540, 960, 260, 6 * t, 15)
        for q in range(3):
            add(arr, lambda d, s, q=q: d.ellipse(((540 - 420 - 40 * q) * s, (960 - 120 - 20 * q) * s, (540 + 420 + 40 * q) * s, (960 + 120 + 20 * q) * s), outline=(255, 120, 60), width=max(1, int(3 * s))), 4, .5)
        yrs = int(min(13000, 13000 * ease(v / 1.0)))
        return [lambda: big(img, t, -1, f"{yrs:,} YEARS", 300, 200, AMBER), lambda: tg(img, t, t0 + .1, "THE LEGEND SAYS", 1620, (220, 220, 210), 70, 36)]
    limb(arr, t, 2350, 1400, 30); obj(arr, 540, 900, 3.0 + .15 * v, t * .6, (150, 20, 20), .9)
    add(arr, lambda d, s: d.ellipse((600 * s, 820 * s, 640 * s, 860 * s), fill=(255, 60, 50)), 12, .9 * (.5 + .5 * math.sin(t * 5)))
    return [lambda: big(img, t, wt(7, 0) - .1, "SILENT.", 280, 200, WHITE), lambda: big(img, t, wt(7, 1) - .1, "WATCHING.", 1560, 200, RED)]

def s_question(t, arr, img, t0):
    c = [t0, ps(9) - .06]; j, v = shots(t, c)
    space(arr, t, -8 * t)
    if j == 0:
        add(arr, lambda d, s: d.rectangle((538 * s, 300 * s, 542 * s, 1600 * s), fill=(200, 200, 200)), 0, .6)
        obj(arr, 280, 900, .9, t, (200, 30, 30)); obj(arr, 800, 900, .9, t + 2, None)
        def junk(d):
            for i in range(6):
                a = i * 1.1 + t * .3; d.rectangle((800 + 220 * math.cos(a) - 12, 900 + 260 * math.sin(a) - 8, 800 + 220 * math.cos(a) + 12, 900 + 260 * math.sin(a) + 8), fill=(150, 150, 150, 255))
        over(arr, junk)
        return [lambda: big(img, t, wt(8, 0) - .1, "ALIEN PROBE", 420, 120, RED, x=280, mx=500), lambda: big(img, t, wt(8, 2) - .1, "SPACE JUNK", 420, 120, AMBER, x=800, mx=500),
                lambda: tg(img, t, wt(8, 4) - .1, "COMMENT ONE WORD 👇".replace("👇", ""), 1560, WHITE, 540, 44, True)]
    limb(arr, t, 2250, 1400, 60); obj(arr, 540 + 20 * v, 860, 1.2, t)
    return [lambda: big(img, t, wt(9, 1) - .1, "1 REAL FIND", 300, 170, AMBER), lambda: big(img, t, wt(9, 7) - .1, "EVERY DAY", 460, 150, WHITE), lambda: tg(img, t, wt(9, 10) - .1, "FOLLOW FOR TOMORROW'S", 1600, AMBER, 540, 44, True)]

def blanket(arr, x, y, sc, t, k=1.0):
    def f(d):
        P = []
        for i in range(24):
            u = i / 24 * 2 * math.pi; r = 1 + .18 * math.sin(3 * u + t * 1.5) + .1 * math.sin(5 * u - t)
            P.append((x + 170 * sc * r * math.cos(u + .2 * t), y + 110 * sc * r * math.sin(u + .2 * t)))
        d.polygon(P, fill=(200, 175, 110, int(255 * k)))
        d.polygon([(x + (px - x) * .6, y + (py - y) * .6 - 8 * sc) for px, py in P], fill=(150, 125, 75, int(255 * k)))
    over(arr, f)

def s_twist(t, arr, img, t0):
    c = [t0, ps(11) - .06, wt(11, 9) - .06, ps(12) - .06]; j, v = shots(t, c)
    space(arr, t, -6 * t)
    if j == 0:
        limb(arr, t, 2300, 1400, 0); obj(arr, 540, 900, 1.5 - .1 * v, t)
        fl = max(0, 1 - v / .25); arr[:] = arr + fl * 140
        return [lambda: big(img, t, wt(10, 1) - .1, "THE TWIST", 300, 230, AMBER)]
    if j in (1, 2):
        limb(arr, t, 3100, 1500, -20); station(arr, 300, 1100, 1.3); astro(arr, 420, 860, 1.0, t)
        dx = 0 if j == 1 else 260 * ease(v / 1.6)
        blanket(arr, 640 + dx, 700 - .4 * dx, .9, t)
        return [lambda: big(img, t, wt(11, 5) - .1, "JERRY ROSS", 300, 170, WHITE), lambda: big(img, t, wt(11, 9) - .1, "THERMAL BLANKET", 1560, 170, AMBER), lambda: tg(img, t, t0 + .1, "STS-88 SPACEWALK · DEC 1998", 1700, CYAN, 70, 34), lambda: REC(img, t)]
    limb(arr, t, 2250, 1400, -30); obj(arr, 560, 880, 1.3, t); viewfinder(arr, .8)
    return [lambda: big(img, t, wt(12, 0) - .1, "NASA:", 260, 150, WHITE), lambda: big(img, t, wt(12, 2) - .1, "A LOST BLANKET", 1560, 170, AMBER)]

def s_end(t, arr, img, t0):
    if t < TOTAL - LOOPCUT:
        v = t - t0; p = ease((v - .6) / 1.0); u = t - TOTAL
        space(arr, t, -6 * u); limb(arr, t)
        obj(arr, 540 * (1 - p) + 540 * p, 860 * (1 - p) + (900 - 6 * u) * p, 1.3 * (1 - p) + (1.9 + .02 * u) * p, t * (1 - p) + (u + 1) * p)
        return [lambda: big(img, t, wt(13, 1) - .1, "BELIEVERS STILL ASK...", 300, 130, WHITE), lambda: endtext(img, t)]
    o = s_hook(t, arr, img, 0, t - TOTAL); return o[:2] + [lambda: endtext(img, t)]

def build2(F, idx):
    B = [0.0] + [ps(i) - 0.10 for i in idx] + [TOTAL]
    return [(B[j], B[j + 1], (lambda f, t0: (lambda t, a, i: f(t, a, i, t0)))(F[j], B[j])) for j in range(len(F))]
SC = build2([s_hook, s_shuttle, s_camera, s_internet, s_knight, s_question, s_twist, s_end], [1, 3, 4, 5, 8, 10, 13])
IMPACTS = [wt(0, 3), wt(3, 6), wt(5, 4), wt(6, 8), wt(11, 10), wt(12, 0)]
