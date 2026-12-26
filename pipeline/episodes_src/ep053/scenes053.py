HL = set("lamp sunlight black seadevil anglerfish glow fishing rod bacteria light jaws snap 150 dead nets 2014 robot alive 580 2025 tenerife never deep shallow comment word real strange every day follow surface broad daylight 2 kilometres beach died hours belongs".split())
REDW = {"dead", "died", "never", "snap"}
CY_ = (110, 220, 255)
# ---------- black seadevil (Melanocetus johnsonii), drawn in code ----------
def _T(cx, cy, s, ang, dirn):
    ca, sa = math.cos(ang), math.sin(ang)
    return lambda x, y: (cx + s * (dirn * x * ca - y * sa), cy + s * (dirn * x * sa + y * ca))
def angler(arr, cx, cy, s, t, ang=0.0, dirn=1, mouth=0.35, lure=1.0, k=1.0, day=0.0):
    T = _T(cx, cy, s, ang, dirn); sw = math.sin(t * 2.1)
    # body: globular, hump on top, tapering to the tail
    B = []
    for th in np.linspace(0, 2 * math.pi, 64, endpoint=False):
        x = math.cos(th); y = math.sin(th)
        r = 1 + .06 * math.sin(3 * th + t)
        yy = y * (.82 + .12 * max(0, -y) * max(0, x + .2))
        if x < -.55: yy *= 1 - .55 * (-.55 - x) / .45
        B.append(T(x * r, yy * r))
    tail = [T(-.95, -.12), T(-1.55, -.55 + .1 * sw), T(-1.45, 0), T(-1.55, .55 + .1 * sw), T(-.95, .12)]
    dors = [T(-.45, -.72), T(-.75, -.88 + .05 * sw), T(-.85, -.52)]
    anal = [T(-.5, .62), T(-.8, .82 - .05 * sw), T(-.85, .45)]
    pect = [T(-.05, .15), T(-.45, -.05 + .12 * sw), T(-.5, .25), T(-.4, .45 - .1 * sw)]
    # jaws (open by `mouth`)
    m = mouth; up = [T(1.02, -.18), T(.7, -.05), T(.3, .12)]
    lo = [T(1.12, .02 + .55 * m), T(.75, .2 + .4 * m), T(.3, .2)]
    hole = up + lo[::-1]
    body_c = tuple(int(c * (1 - day) + d * day) for c, d in zip((14, 12, 16), (48, 46, 52)))
    if day < .5: add(arr, lambda d, sc: d.ellipse(((cx - 1.8 * s) * sc, (cy - 1.5 * s) * sc, (cx + 1.8 * s) * sc, (cy + 1.5 * s) * sc), fill=(8, 26, 40)), 60, .8 * lure * k)
    def body(d):
        a = int(255 * k)
        for P in (tail, dors, anal): d.polygon(P, fill=body_c + (int(a * .85),))
        d.polygon(B, fill=body_c + (a,))
        d.polygon(hole, fill=(26, 4, 8, a))
        d.polygon(pect, fill=tuple(min(255, c + 14) for c in body_c) + (int(a * .8),))
        for P in (up, lo):  # needle teeth
            for i in range(9):
                u = i / 8; ax = P[0][0] + (P[2][0] - P[0][0]) * u * .85; ay = P[0][1] + (P[2][1] - P[0][1]) * u * .85
                sgn = 1 if P is up else -1; L = s * (.16 - .08 * u) * (.6 + .6 * m); w = s * .022
                d.polygon([(ax - w, ay), (ax + w, ay), (ax + dirn * .15 * L, ay + sgn * L)], fill=(225, 230, 240, int(a * .92)))
    over(arr, body)
    # skin bumps / speckle and rim light
    rr = np.random.default_rng(3)
    def bumps(d, sc):
        for _ in range(70):
            x, y = rr.uniform(-.9, .95), rr.uniform(-.7, .7)
            if x * x + y * y / .6 > .85: continue
            X, Y = T(x, y); q = s * .012
            d.ellipse(((X - q) * sc, (Y - q) * sc, (X + q) * sc, (Y + q) * sc), fill=(70, 80, 95))
    add(arr, bumps, 0, .35 * k + .4 * day)
    rim = [T(math.cos(a2) * 1.0, math.sin(a2) * .86) for a2 in np.linspace(-2.3, .1, 24)]
    S = lambda pts, sc: [(x * sc, y * sc) for x, y in pts]
    add(arr, lambda d, sc: d.line(S(rim, sc), fill=(90, 170, 220), width=max(1, int(s * .025 * sc))), 5, (.25 + .6 * lure) * k + .3 * day)
    ex, ey = T(.5, -.38); q = s * .045
    add(arr, lambda d, sc: d.ellipse(((ex - q) * sc, (ey - q) * sc, (ex + q) * sc, (ey + q) * sc), fill=(150, 170, 180)), 0, k)
    # illicium (fishing rod) + esca (lure)
    rod = [T(.55 + .5 * u + .08 * u * sw, -.78 - .75 * math.sin(u * 2.2) + .25 * u * u) for u in np.linspace(0, 1, 18)]
    over(arr, lambda d: d.line(rod, fill=(40, 40, 48, int(255 * k)), width=max(2, int(s * .03)), joint="curve"))
    lx, ly = rod[-1]; r = s * .075; pul = .85 + .15 * math.sin(t * 5)
    over(arr, lambda d: d.ellipse((lx - r, ly - r, lx + r, ly + r), fill=(60, 70, 80, int(255 * k))))
    if lure > 0:
        add(arr, lambda d, sc: d.ellipse(((lx - r) * sc, (ly - r) * sc, (lx + r) * sc, (ly + r) * sc), fill=(200, 250, 255)), 2, lure * k)
        add(arr, lambda d, sc: d.ellipse(((lx - 2.6 * r) * sc, (ly - 2.6 * r) * sc, (lx + 2.6 * r) * sc, (ly + 2.6 * r) * sc), fill=(60, 190, 255)), 40, lure * pul * k)
        add(arr, lambda d, sc: d.ellipse(((lx - 6 * r) * sc, (ly - 6 * r) * sc, (lx + 6 * r) * sc, (ly + 6 * r) * sc), fill=(20, 80, 130)), 90, .7 * lure * pul * k)
    return lx, ly
def fish(arr, x, y, s, dirn=1, k=1.0):
    pts = [(x + dirn * s * a, y + s * b) for a, b in [(-1, 0), (-.6, -.32), (.2, -.36), (.7, -.12), (1.15, -.4), (1.05, 0), (1.15, .4), (.7, .12), (.2, .34), (-.6, .3)]]
    over(arr, lambda d: d.polygon(pts, fill=(70, 84, 96, int(255 * k))))
    add(arr, lambda d, sc: d.line([(a * sc, b * sc) for a, b in pts[:5]], fill=(170, 200, 215), width=max(1, int(5 * sc))), 3, .9 * k)
def water(arr, t, a=(3, 12, 22), b=(0, 1, 4)): arr[:] = grad(a, b, .8); snow(arr, t, .035, bright=.45)
def hud(img, t, label="ROV"):
    d = ImageDraw.Draw(img); f = font(FONT_SMB, 34)
    for x0, y0, dx, dy in [(60, 140, 1, 1), (1020, 140, -1, 1), (60, 1500, 1, -1), (1020, 1500, -1, -1)]:
        d.line([(x0, y0 + 70 * dy), (x0, y0), (x0 + 70 * dx, y0)], fill=(230, 230, 220, 220), width=5)
    if int(t * 2) % 2 == 0: d.ellipse((90, 175, 120, 205), fill=(255, 50, 50, 255))
    d.text((135, 170), "REC  " + label, font=f, fill=(240, 240, 230, 255), stroke_width=3, stroke_fill=(0, 0, 0, 200))
def daywater(arr, t, v=0):
    arr[:] = grad((70, 170, 215), (10, 60, 110), 1.0)
    arr[:] = screen(arr, RAYS[..., None] * (140, 150, 130))
    snow(arr, t, .02, bright=.35, color=(220, 240, 250))

# ---------- scenes ----------
def s_hook(t, arr, img, t0, u=None):
    u = t if u is None else u
    water(arr, u); angler(arr, 500 - 10 * u, 1020, 390 + 10 * u, u, -.05, mouth=.45)
    return [lambda: big(img, t, -1, "ITS OWN", 250, 200), lambda: big(img, t, -1, "LAMP", 440, 260, CYAN), lambda: REC(img, t)]

def s_dark(t, arr, img, t0):
    v = t - t0; water(arr, t, (1, 6, 12), (0, 0, 2))
    lx, ly = angler(arr, 620 - 40 * v, 980, 230, t, .05, mouth=.3, k=.5 + .1 * v)
    return [lambda: big(img, t, wt(1, 2) - .1, "NO SUNLIGHT", 300, 210), lambda: big(img, t, wt(1, 5) - .1, "EVER", 490, 200, AMBER), lambda: tg(img, t, t0 + .2, "PITCH BLACK, HUNDREDS OF METRES DOWN · RECREATION", 1660)]

def s_name(t, arr, img, t0):
    c = [t0, wt(2, 4) - .06]; j, v = shots(t, c)
    if j == 0:
        water(arr, t); angler(arr, 560 + 20 * v, 960, 380, t, .08, dirn=-1, mouth=.5)
        return [lambda: big(img, t, wt(2, 2) - .1, "BLACK SEADEVIL", 280, 200, AMBER), lambda: REC(img, t)]
    water(arr, t); angler(arr, 520, 1000, 300 + 40 * v, t, -.1, mouth=.35)
    return [lambda: big(img, t, c[1], "ANGLERFISH", 300, 230), lambda: tg(img, t, c[1] + .1, "MELANOCETUS JOHNSONII · RECREATION", 1660)]

def s_lure(t, arr, img, t0):
    c = [t0, wt(3, 6) - .06]; j, v = shots(t, c)
    if j == 0:  # macro on the lure
        water(arr, t, (1, 6, 12)); angler(arr, 250 - 30 * v, 1450, 900, t, -.05, mouth=.3)
        return [lambda: big(img, t, wt(3, 1) - .1, "THE GLOW", 300, 230, CYAN), lambda: REC(img, t)]
    water(arr, t, (1, 6, 12)); lx, ly = angler(arr, 330, 1230, 640, t, -.05, mouth=.3)
    r = 120 - 30 * ease(v / .5); add(arr, lambda d, sc: d.ellipse(((lx - r) * sc, (ly - r) * sc, (lx + r) * sc, (ly + r) * sc), outline=ORG, width=max(1, int(8 * sc))), 0, .9)
    return [lambda: big(img, t, c[1], "BACTERIA", 250, 240, AMBER), lambda: tg(img, t, c[1] + .1, "GLOWING BACTERIA LIVE INSIDE THE LURE · RECREATION", 1660)]

def s_hunt(t, arr, img, t0):
    c = [t0, wt(4, 6) - .06]; j, v = shots(t, c)
    if j == 0:
        p = ease(v / (c[1] - t0)); water(arr, t); lx, ly = angler(arr, 400, 1050, 300, t, 0, mouth=.3)
        fish(arr, 1150 - 420 * p, ly + 40 + 60 * (1 - p), 70, -1)
        return [lambda: big(img, t, wt(4, 4) - .1, "TO THE LIGHT", 300, 210, CYAN), lambda: REC(img, t)]
    q = ease(v / .18); water(arr, t); angler(arr, 430 + 40 * q, 1050, 300 + 30 * q, t, 0, mouth=.85 * (1 - q) + .05)
    if q < 1: fish(arr, 700, 1010, 70, -1, k=1 - q)
    return [lambda: big(img, t, wt(4, 9) - .1, "SNAP", 340, 330, RED), lambda: REC(img, t)]

def s_nets(t, arr, img, t0):  # twist: only ever seen dead
    c = [t0, wt(5, 7) - .06]; j, v = shots(t, c)
    if j == 0:
        arr[:] = grad((40, 34, 28), (10, 8, 6), 1.0)
        over(arr, lambda d: d.rounded_rectangle((300, 600, 780, 1320), 40, fill=(150, 170, 150, 70), outline=(200, 210, 200, 200), width=8))
        over(arr, lambda d: d.rectangle((330, 560, 750, 620), fill=(80, 70, 60, 255)))
        over(arr, lambda d: d.rectangle((310, 760, 770, 1300), fill=(150, 140, 70, 60)))
        angler(arr, 560, 1020, 150, 0, .5, mouth=.6, lure=0, k=.8, day=.6)
        over(arr, lambda d: d.rectangle((380, 1140, 700, 1230), fill=(225, 215, 185, 255)))
        return [lambda: big(img, t, t0 + .05, "150 YEARS", 300, 240, AMBER), lambda: tg(img, t, t0 + .1, "SPECIMEN JAR · RECREATION", 1660), lambda: tg(img, t, -1, "MELANOCETUS", 1165, (60, 50, 40), 420, 34)]
    arr[:] = grad((20, 40, 55), (2, 8, 14), .8); snow(arr, t, .05, bright=.4)
    def net(d, sc):
        for i in range(-12, 13):
            x = 540 + 70 * i
            d.line([((x - 300) * sc, 300 * sc), ((x + 300) * sc, 1500 * sc)], fill=(120, 130, 120), width=max(1, int(3 * sc)))
            d.line([((x + 300) * sc, 300 * sc), ((x - 300) * sc, 1500 * sc)], fill=(120, 130, 120), width=max(1, int(3 * sc)))
    angler(arr, 560, 980 + 80 * v, 230, 0, 1.2, mouth=.6, lure=0, k=.85)
    add(arr, net, 0, .55)
    return [lambda: big(img, t, wt(5, 8) - .1, "ONLY DEAD", 300, 260, RED), lambda: tg(img, t, wt(5, 9), "HAULED UP IN DEEP-SEA NETS · RECREATION", 1660)]

def s_rov(t, arr, img, t0):
    c = [t0, wt(6, 5) - .06, wt(6, 8) - .06]; j, v = shots(t, c)
    if j == 0:
        p = ease(v / 2); water(arr, t, (6, 22, 34)); y = 500 + 300 * p
        over(arr, lambda d: d.rounded_rectangle((330, y, 750, y + 300), 30, fill=(225, 190, 50, 255)))
        over(arr, lambda d: d.rectangle((360, y + 300, 720, y + 360), fill=(60, 60, 60, 255)))
        add(arr, lambda d, s: d.polygon([(540 * s, (y + 330) * s), (200 * s, (y + 1100) * s), (880 * s, (y + 1100) * s)], fill=(60, 120, 150)), 40, .45)
        return [lambda: big(img, t, wt(6, 2) - .1, "2014", 300, 280, AMBER), lambda: big(img, t, wt(6, 4) - .1, "A ROBOT", 1420, 170), lambda: tg(img, t, t0 + .2, "MBARI ROBOT SUB, MONTEREY BAY · RECREATION", 1660)]
    water(arr, t, (8, 26, 34), (1, 4, 6)); angler(arr, 560 - 15 * v, 980, 290 + 25 * v, t, .05, dirn=-1, mouth=.4)
    arr[:] = arr * .92 + np.random.default_rng(int(t * 30)).normal(0, 5, (H // 4, W // 4)).repeat(4, 0).repeat(4, 1)[..., None]
    out = [lambda: hud(img, t, "MBARI ROV"), lambda: tg(img, t, -1, "RECREATION OF THE FOOTAGE", 1660)]
    if j == 1: out.append(lambda: big(img, t, c[1] - .02, "ALIVE", 330, 280, CYAN))
    else: out.append(lambda: big(img, t, c[2], "580 M DOWN", 330, 230, AMBER)); out.append(lambda: tg(img, t, -1, f"DEPTH {int(560 + 20 * min(1, v / .6))} M", 1420, (240, 240, 230), 680, 38))
    return out

def s_tenerife(t, arr, img, t0):
    c = [t0, wt(7, 6) - .06, wt(7, 9) - .06]; j, v = shots(t, c)
    if j < 2:  # map pin
        arr[:] = grad((10, 40, 70), (2, 14, 30), 1.0)
        isl = [(380, 900), (470, 820), (600, 780), (720, 800), (760, 860), (690, 960), (560, 1010), (430, 990)]
        over(arr, lambda d: d.polygon(isl, fill=(70, 80, 60, 255)))
        over(arr, lambda d: d.polygon([(560, 840), (590, 790), (620, 845)], fill=(220, 220, 220, 255)))
        p = ease(v / .4) if j == 1 else 0
        if j == 1:
            add(arr, lambda d, s: d.ellipse(((700 - 40 * (2 - p)) * s, (1000 - 40 * (2 - p)) * s, (700 + 40 * (2 - p)) * s, (1000 + 40 * (2 - p)) * s), outline=(255, 140, 40), width=max(1, int(8 * s))), 0, 1)
            add(arr, lambda d, s: d.ellipse((685 * s, 985 * s, 715 * s, 1015 * s), fill=(255, 80, 60)), 6, 1)
        out = [lambda: big(img, t, wt(7, 2) - .1, "2025", 300, 260, AMBER), lambda: tg(img, t, t0 + .2, "CANARY ISLANDS, SPAIN", 1660)]
        if j == 1: out.append(lambda: big(img, t, c[1], "TENERIFE", 1420, 180))
        return out
    water(arr, t, (1, 6, 12)); angler(arr, 540, 1000, 260, t, 0, mouth=.35)
    over(arr, lambda d: d.rectangle((0, 0, W, H), fill=(0, 0, 0, int(160 * ease(v / 1.2)))))
    return [lambda: big(img, t, c[2], "WHERE IT SHOULD", 290, 170), lambda: big(img, t, wt(7, 12) - .1, "NEVER BE", 470, 260, RED)]

def s_q(t, arr, img, t0):
    v = t - t0; c1 = wt(8, 3) - .08; a = np.zeros_like(arr); water(a, t, (1, 5, 10), (0, 0, 2)); b = a.copy(); daywater(b, t)
    angler(a, 300, 1000, 150, t, 0, mouth=.4); angler(b, 790, 1000, 150, t + 1, 0, dirn=-1, mouth=.4, lure=.3, day=.7)
    sp = 540 + 10 * math.sin(v * 3); arr[:] = np.where((xx < sp)[..., None], a, b); add(arr, lambda d, s: d.line([(sp * s, 0), (sp * s, H * s)], fill=(255, 255, 255), width=max(1, int(8 * s))), 18)
    return [lambda: big(img, t, t0 + .05, "DEEP", 560, 220, CYAN, x=270, mx=480), lambda: big(img, t, wt(8, 2) - .1, "SHALLOW", 560, 200, AMBER, x=810, mx=480), lambda: big(img, t, c1, "COMMENT ONE WORD", 280, 150), lambda: REC(img, t)]

def s_follow(t, arr, img, t0):
    c = [t0, wt(9, 7) - .08, wt(9, 10) - .08]; j, v = shots(t, c)
    if j == 0: water(arr, t); angler(arr, 520 + 40 * v, 1000, 260, t, .1, dirn=-1, mouth=.4); return [lambda: big(img, t, t0 + .1, "ONE REAL FIND", 300, 200)]
    if j == 1: water(arr, t, (2, 10, 20)); angler(arr, 260, 1400, 800, t, -.05, mouth=.3); return [lambda: big(img, t, c[1], "EVERY DAY", 300, 270, AMBER)]
    water(arr, t); angler(arr, 540, 1000, 330 - 30 * v, t, 0, mouth=.4); return [lambda: big(img, t, c[2], "FOLLOW", 300, 330, AMBER), lambda: REC(img, t)]

def s_day(t, arr, img, t0):  # the payoff
    c = [t0, wt(10, 5) - .06, wt(10, 8) - .06]; j, v = shots(t, c)
    if j == 0:
        daywater(arr, t); over(arr, lambda d: d.rectangle((0, 0, W, 330), fill=(190, 225, 240, 255)))
        def surf(d, s):
            pts = [(x * s, (330 + 14 * math.sin(x / 60 + t * 3)) * s) for x in range(0, W + 20, 20)]
            d.line(pts, fill=(255, 255, 255), width=max(1, int(10 * s)))
        add(arr, surf, 3, 1)
        angler(arr, 560 + 30 * v, 560, 220, t, -.1, mouth=.4, lure=.3, day=.75)
        return [lambda: big(img, t, wt(10, 3) - .1, "AT THE SURFACE", 1420, 170), lambda: tg(img, t, t0 + .2, "TENERIFE, FEBRUARY 2025 · RECREATION", 1660)]
    if j == 1:
        daywater(arr, t); angler(arr, 540, 900, 330 + 30 * v, t, .05, dirn=-1, mouth=.45, lure=.25, day=.8)
        return [lambda: big(img, t, c[1], "BROAD DAYLIGHT", 300, 180, AMBER, mx=900), lambda: REC(img, t)]
    arr[:] = grad((150, 205, 235), (40, 120, 170), 1.0)
    over(arr, lambda d: d.polygon([(0, 1100), (300, 1040), (700, 1080), (1080, 1020), (1080, 1300), (0, 1300)], fill=(225, 205, 160, 255)))
    over(arr, lambda d: d.rectangle((0, 1300, W, H), fill=(30, 110, 150, 255)))
    over(arr, lambda d: d.polygon([(0, 1050), (200, 900), (420, 960), (620, 860), (900, 940), (1080, 900), (1080, 1040), (0, 1110)], fill=(110, 105, 85, 255)))
    p = ease(v / 1.0); dx = 540 - 260 * p
    add(arr, lambda d, s: d.line([(dx * s, 1600 * s), (540 * s, 1180 * s)], fill=(255, 180, 70), width=max(1, int(6 * s))), 0, .9)
    add(arr, lambda d, s: d.ellipse(((540 - 22) * s, (1580 - 22) * s, (540 + 22) * s, (1580 + 22) * s), fill=(255, 80, 60)), 6, 1)
    return [lambda: big(img, t, c[2], "2 KM", 400, 300, AMBER), lambda: big(img, t, wt(10, 10) - .1, "FROM THE BEACH", 650, 160)]

def s_end(t, arr, img, t0):
    if t < TOTAL - LOOPCUT:
        v = t - t0; p = ease(v / 3.0)
        a = np.zeros_like(arr); daywater(a, t); b = np.zeros_like(arr); water(b, t)
        arr[:] = a * (1 - p) + b * p
        angler(arr, 540 - 60 * p, 900 + 120 * p, 260 + 70 * p, t, .05 - .1 * p, mouth=.4, lure=.25 + .75 * p, day=.8 * (1 - p), k=1)
        return [lambda: big(img, t, wt(11, 1) - .1, "DIED WITHIN HOURS", 300, 190, RED, t1=wt(11, 4) - .05), lambda: big(img, t, wt(11, 5) - .1, "DOWN WHERE IT BELONGS", 300, 150, AMBER), lambda: endtext(img, t)]
    o = s_hook(t, arr, img, 0, t - TOTAL); return o[:3] + [lambda: endtext(img, t)]

SC = build([s_hook, s_dark, s_name, s_lure, s_hunt, s_nets, s_rov, s_tenerife, s_q, s_follow, s_day, s_end], None)
IMPACTS = [wt(2, 3), wt(3, 8), wt(4, 9), wt(5, 8), wt(6, 7), wt(7, 6), wt(8, 0), wt(8, 2), wt(10, 4), wt(10, 8), wt(11, 1)]
