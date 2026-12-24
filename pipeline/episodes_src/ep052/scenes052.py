HL = set("fish see-through head dots eyes robot 600 metres california barreleye nostrils real clear dome green barrels straight up forehead sunlight shadows flashes light roll forward tilts strike cute creepy comment word shield stinging tentacles real strange every day follow strangest 1939 70 years nets destroying nobody".split())
REDW = {"not", "nostrils", "creepy", "destroying", "stinging"}
GRN = (90, 255, 110)
def _tf(cx, cy, s, ang):
    ca, sa = math.cos(ang), math.sin(ang)
    return lambda x, y: (cx + s * (x * ca - y * sa), cy + s * (x * sa + y * ca))
def _hh(x): return max(.05, .30 * (1 - ((x + .02) / 1.04) ** 2) ** .55) if abs(x + .02) < 1.04 else .05
def water(arr, t, a=(5, 22, 36), b=(0, 3, 8)): arr[:] = grad(a, b, .8); snow(arr, t, .04, bright=.6)
# ---------- barreleye (Macropinna microstoma), drawn in code, facing left ----------
def barreleye(arr, cx, cy, s, t, ang=0.0, eye=0.0, glow=0.0, k=1.0, nost=0.0, dome=1.0, beams=0.0, sepia=False):
    T = _tf(cx, cy, s, ang); S = lambda pts, sc: [(x * sc, y * sc) for x, y in pts]; fl = math.sin(t * 2.3)
    if not sepia: add(arr, lambda d, sc: d.ellipse(((cx - 1.7 * s) * sc, (cy - 1.2 * s) * sc, (cx + 1.7 * s) * sc, (cy + 1.2 * s) * sc), fill=(14, 34, 48)), 60, k)
    xs = np.linspace(-1, 1.0, 40)
    up = [T(x, -_hh(x) + .04 + .02 * math.sin(3 * x + t)) for x in xs]; lo = [T(x, _hh(x) + .02) for x in xs[::-1]]
    body = up + lo
    BODY = (150, 120, 90) if sepia else (62, 46, 34); LT = (200, 170, 130) if sepia else (150, 118, 82)
    # tail + fins (translucent)
    tl = [T(.98, -.05), T(1.32, -.32 + .04 * fl), T(1.22, 0), T(1.32, .32 + .04 * fl), T(.98, .07)]
    pa = .25 * fl; pec = [T(-.2, .12)] + [T(-.2 + .62 * math.cos(math.radians(a) + pa), .12 + .5 * math.sin(math.radians(a) + pa)) for a in range(35, 150, 12)]
    dor = [T(.35, -.24), T(.55, -.42), T(.7, -.18)]; pel = [T(.25, .25), T(.45, .5 - .05 * fl), T(.6, .2)]
    def fins(d):
        for P_, a_ in ((tl, 120), (pec, 80), (dor, 110), (pel, 90)): d.polygon(P_, fill=(170, 150, 130, int(a_ * k)))
        for q in pec[1:]: d.line([pec[0], q], fill=(220, 200, 170, int(110 * k)), width=max(2, int(s * .01)))
    over(arr, fins)
    over(arr, lambda d: d.polygon(body, fill=BODY + (int(255 * k),)))
    def scales(d, sc):
        for i, x in enumerate(np.linspace(-.25, .9, 11)):
            for y in np.linspace(-_hh(x) + .1, _hh(x) - .06, 4):
                X, Y = T(x + .03 * (i % 2), y); r = s * .07
                d.arc(((X - r) * sc, (Y - r) * sc, (X + r) * sc, (Y + r) * sc), 100, 260, fill=LT, width=max(1, int(s * .008 * sc)))
    add(arr, scales, 0, .55 * k)
    add(arr, lambda d, sc: d.line(S(up, sc), fill=LT, width=max(1, int(s * .015 * sc))), 3, .6 * k)
    # mouth + nostrils (the fake "eyes")
    over(arr, lambda d: d.line([T(-1.0, .05), T(-.9, .08)], fill=(20, 10, 8, int(255 * k)), width=max(2, int(s * .018))))
    for nx, ny in ((-.86, -.08), (-.79, -.11)):
        X, Y = T(nx, ny); r = s * .04
        over(arr, lambda d, X=X, Y=Y, r=r: d.ellipse((X - r * 1.35, Y - r * 1.35, X + r * 1.35, Y + r * 1.35), fill=(150, 130, 105, int(255 * k))))
        over(arr, lambda d, X=X, Y=Y, r=r: d.ellipse((X - r, Y - r, X + r, Y + r), fill=(8, 6, 6, int(255 * k))))
        add(arr, lambda d, sc, X=X, Y=Y, r=r: d.ellipse(((X - r * .35) * sc, (Y - r * .7) * sc, (X + r * .05) * sc, (Y - r * .3) * sc), fill=(230, 230, 220)), 0, .6 * k)
        if nost > 0: add(arr, lambda d, sc, X=X, Y=Y, r=r: d.ellipse(((X - r * 1.6) * sc, (Y - r * 1.6) * sc, (X + r * 1.6) * sc, (Y + r * 1.6) * sc), outline=RED, width=max(1, int(s * .012 * sc))), 4, nost)
    if dome <= 0: return
    # tubular green eyes inside the dome
    a = math.radians(-90 - 90 * eye)
    for j, (bx, by) in enumerate(((-.30, -.20), (-.43, -.18))):
        dx, dy = math.cos(a), math.sin(a); px, py = -dy, dx; L_, wd = .34, .075
        poly = [T(bx + px * wd, by + py * wd), T(bx + dx * L_ + px * wd * 1.15, by + dy * L_ + py * wd * 1.15), T(bx + dx * L_ - px * wd * 1.15, by + dy * L_ - py * wd * 1.15), T(bx - px * wd, by - py * wd)]
        kk = k * (.75 if j == 0 else 1)
        over(arr, lambda d, poly=poly, kk=kk: d.polygon(poly, fill=(30, 120, 55, int(235 * kk))))
        add(arr, lambda d, sc, poly=poly: d.polygon(S(poly, sc), fill=(40, 170, 70)), s * .05, .35 * kk * (1 + glow))
        lx, ly = T(bx + dx * L_, by + dy * L_); r = s * .085
        add(arr, lambda d, sc, lx=lx, ly=ly, r=r: d.ellipse(((lx - r) * sc, (ly - r) * sc, (lx + r) * sc, (ly + r) * sc), fill=GRN), 3, .9 * kk)
        add(arr, lambda d, sc, lx=lx, ly=ly, r=r: d.ellipse(((lx - r) * sc, (ly - r) * sc, (lx + r) * sc, (ly + r) * sc), fill=GRN), s * .12, (.45 + glow) * kk)
        if beams > 0:
            ex, ey = T(bx + dx * 2.6, by + dy * 2.6); ax, ay = T(bx + dx * 2.6 + px * .5, by + dy * 2.6 + py * .5); bx2, by2 = T(bx + dx * 2.6 - px * .5, by + dy * 2.6 - py * .5)
            add(arr, lambda d, sc, lx=lx, ly=ly, ax=ax, ay=ay, bx2=bx2, by2=by2: d.polygon([(lx * sc, ly * sc), (ax * sc, ay * sc), (bx2 * sc, by2 * sc)], fill=(60, 200, 90)), 30, beams * .35 * kk)
    # the clear dome (fluid-filled shield)
    D = [T(-.38 + .56 * math.cos(th), -.2 + .5 * math.sin(th) * (1 if th > math.pi else 0)) for th in np.linspace(math.pi, 2 * math.pi, 40)]
    over(arr, lambda d: d.polygon(D, fill=(150, 220, 240, int(28 * k * dome))))
    add(arr, lambda d, sc: d.line(S(D, sc), fill=(170, 235, 255), width=max(1, int(s * .012 * sc))), 2, .8 * k * dome)
    add(arr, lambda d, sc: d.line(S(D, sc), fill=(120, 210, 255), width=max(1, int(s * .02 * sc))), s * .05, (.4 + glow * .5) * k * dome)
    sp = [T(-.38 + .46 * math.cos(th), -.2 + .4 * math.sin(th)) for th in np.linspace(math.radians(205), math.radians(250), 10)]
    add(arr, lambda d, sc: d.line(S(sp, sc), fill=(255, 255, 255), width=max(1, int(s * .02 * sc))), 3, .7 * k * dome)
def rov(arr, x, y, k=1.0):
    add(arr, lambda d, s: d.polygon([(x * s - 60 * s, (y + 90) * s), ((x - 330) * s, (y + 900) * s), ((x + 330) * s, (y + 900) * s), (x * s + 60 * s, (y + 90) * s)], fill=(70, 120, 150)), 40, .45 * k)
    over(arr, lambda d: d.rounded_rectangle((x - 150, y - 60, x + 150, y + 80), 16, fill=(230, 190, 40, int(255 * k))))
    over(arr, lambda d: d.rectangle((x - 150, y + 80, x + 150, y + 110), fill=(60, 60, 60, int(255 * k))))
    for xx_ in (x - 90, x + 90): add(arr, lambda d, s, xx_=xx_: d.ellipse(((xx_ - 26) * s, (y + 70) * s, (xx_ + 26) * s, (y + 122) * s), fill=(255, 250, 220)), 10, k)
def jelly(arr, x, y, s, t, k=1.0, flash=0.0, dark=True):
    col = (8, 14, 20) if dark else (120, 160, 200)
    over(arr, lambda d: d.chord((x - s, y - s * .7, x + s, y + s * .7), 180, 360, fill=col + (int(230 * k),)))
    for i in range(6):
        pts = [(x - s * .8 + i * s * .32 + 8 * math.sin(t * 2 + i + j), y + j * s * .35) for j in range(6)]
        over(arr, lambda d, pts=pts: d.line(pts, fill=col + (int(200 * k),), width=max(2, int(s * .05))))
    if flash > 0:
        rr = np.random.default_rng(int(x))
        def f(d, sc):
            for _ in range(12):
                X, Y = x + rr.uniform(-s, s), y + rr.uniform(-.4 * s, 1.6 * s); q = rr.uniform(3, 8); d.ellipse(((X - q) * sc, (Y - q) * sc, (X + q) * sc, (Y + q) * sc), fill=(150, 240, 255))
        add(arr, f, 3, flash); add(arr, f, 22, .6 * flash)
def siph(arr, t, k=1.0):
    st = [(120 + 200 * i + 25 * math.sin(t + i), 330 + 30 * math.sin(t * .7 + i)) for i in range(6)]
    add(arr, lambda d, s: d.line([(a * s, b * s) for a, b in st], fill=(200, 160, 220), width=max(1, int(10 * s))), 4, .8 * k)
    def ten(d, s):
        for i, (a, b) in enumerate(st):
            for j in range(3):
                pts = [(a + 40 * j - 40 + 30 * math.sin(t * 1.5 + i + j + m * .5), b + m * 90) for m in range(9)]
                d.line([(p * s, q * s) for p, q in pts], fill=(230, 150, 190), width=max(1, int(3 * s)))
                for p, q in pts[2::2]: d.ellipse(((p - 6) * s, (q - 6) * s, (p + 6) * s, (q + 6) * s), fill=(255, 70, 90))
    add(arr, ten, 0, .85 * k); add(arr, ten, 14, .4 * k)
def net(arr, p, k=1.0):
    def f(d, s):
        for i in range(-6, 16):
            x = i * 110 + 60 * p; d.line([(x * s, 0), ((x - 500) * s, H * s)], fill=(190, 180, 150), width=max(1, int(5 * s))); d.line([((x - 500) * s, 0), (x * s, H * s)], fill=(190, 180, 150), width=max(1, int(5 * s)))
    add(arr, f, 0, k); add(arr, f, 6, .4 * k)

# ---------- scenes ----------
def s_hook(t, arr, img, t0, u=None):
    u = t if u is None else u
    water(arr, u); barreleye(arr, 590 - 10 * u, 830, 420 + 10 * u, u, .05)
    return [lambda: big(img, t, -1, "SEE-THROUGH", 230, 210), lambda: big(img, t, -1, "HEAD", 420, 230, AMBER), lambda: REC(img, t)]

def s_dots(t, arr, img, t0):
    v = t - t0; s = 640 + 40 * v; water(arr, t); barreleye(arr, 540 + .8 * s, 1050, s, t, .05, nost=ease((t - wt(1, 3)) / .3))
    return [lambda: big(img, t, wt(1, 1) - .1, "TWO DOTS", 300, 230), lambda: big(img, t, wt(1, 5) - .1, "NOT ITS EYES", 500, 170, RED)]

def s_rov(t, arr, img, t0):
    c = [t0, wt(2, 7) - .06]; j, v = shots(t, c)
    if j == 0:
        p = ease((t - t0) / 2.6); water(arr, t, (10, 40, 60), (0, 4, 10)); y = 250 + 650 * p
        add(arr, lambda d, s: d.line([(540 * s, 0), (540 * s, (y - 60) * s)], fill=(200, 200, 190), width=max(1, int(6 * s))))
        rov(arr, 540, y)
        return [lambda: big(img, t, t0 + .1, "ROBOT SUB", 300, 190), lambda: big(img, t, wt(2, 4) - .1, f"{int(round(600 * ease((t - wt(2, 4) + .9) / 1.0), -1))} M", 480, 230, AMBER), lambda: tg(img, t, t0 + .2, "REMOTELY OPERATED VEHICLE · RECREATION", 1660)]
    water(arr, t, (4, 20, 34)); rov(arr, 540, 180, .9); barreleye(arr, 560 - 40 * v, 900, 230, t, .05)
    return [lambda: big(img, t, c[1], "OFF CALIFORNIA", 560, 170, AMBER), lambda: tg(img, t, c[1] + .1, "MBARI, MONTEREY BAY · 600-800 M DEEP", 1660)]

def s_name(t, arr, img, t0):
    v = t - t0; water(arr, t, (6, 26, 40)); barreleye(arr, 880 - 200 * v, 820, 300, t * 1.4, .08 * math.sin(v * 2))
    return [lambda: big(img, t, wt(3, 3) - .1, "BARRELEYE", 330, 230, AMBER), lambda: tg(img, t, wt(3, 3), "MACROPINNA MICROSTOMA · UP TO 15 CM LONG", 1660)]

def s_nost(t, arr, img, t0):
    v = t - t0; s = 1250 + 120 * v; water(arr, t, (3, 14, 24)); barreleye(arr, 540 + .83 * s, 1050 + .1 * s, s, t, .0, nost=ease((t - wt(4, 3)) / .25))
    return [lambda: big(img, t, wt(4, 3) - .1, "NOSTRILS", 330, 270, RED), lambda: REC(img, t)]

def s_dome(t, arr, img, t0):
    v = t - t0; s = 820 - 60 * v; water(arr, t); barreleye(arr, 540 + .38 * s, 1150 + .25 * s, s, t, 0, glow=.6 * ease((t - wt(5, 1)) / .5))
    return [lambda: big(img, t, wt(5, 1) - .1, "REAL EYES", 300, 250, AMBER), lambda: big(img, t, wt(5, 7) - .1, "INSIDE THE DOME", 500, 170)]

def s_up(t, arr, img, t0):
    c = [t0, wt(6, 4) - .06, wt(6, 8) - .06]; j, v = shots(t, c)
    if j == 0:
        water(arr, t, (4, 20, 30)); barreleye(arr, 560, 1150, 560 + 30 * v, t, 0, glow=.7)
        return [lambda: big(img, t, wt(6, 2) - .1, "GREEN BARRELS", 300, 200, (120, 255, 140)), lambda: REC(img, t)]
    if j == 1:
        water(arr, t, (3, 16, 28)); barreleye(arr, 540, 1350, 420, t, 0, glow=.5, beams=ease(v / .6))
        return [lambda: big(img, t, c[1], "STARING UP", 300, 260, AMBER)]
    s = 900 + 50 * v; water(arr, t); barreleye(arr, 540 + .35 * s, 1050 + .35 * s, s, t, 0, glow=.8, beams=1)
    return [lambda: big(img, t, c[2], "THROUGH ITS", 260, 180), lambda: big(img, t, wt(6, 10) - .1, "FOREHEAD", 440, 240, AMBER), lambda: tg(img, t, c[2], "THE DOME IS SEE-THROUGH · RECREATION", 1660)]

def s_hunt(t, arr, img, t0):
    c = [t0, wt(7, 7) - .06]; j, v = shots(t, c)
    arr[:] = grad((28, 60, 90), (0, 3, 8), .55); snow(arr, t, .04, bright=.5)
    add(arr, lambda d, s: d.ellipse((240 * s, -300 * s, 840 * s, 300 * s), fill=(60, 110, 150)), 90, .6 * (1 - .5 * ease((t - t0) / 2)))
    for i, (x, y, s_) in enumerate(((300, 420, 60), (720, 560, 80), (520, 300, 45))): jelly(arr, x + 30 * math.sin(t * .5 + i), y + 10 * v, s_, t, .9, flash=ease((t - wt(7, 13)) / .2) * (.5 + .5 * math.sin(t * 9 + i)) if j == 1 else 0)
    if j == 1: barreleye(arr, 540, 1500, 300, t, 0, glow=.6, beams=.8)
    if j == 0: return [lambda: big(img, t, t0 + .1, "SUNLIGHT", 640, 220), lambda: big(img, t, wt(7, 5) - .1, "ALMOST GONE", 850, 170, AMBER), lambda: tg(img, t, t0 + .2, "LOOKING UP FROM 600 M · RECREATION", 1660)]
    return [lambda: big(img, t, c[1], "SHADOWS", 640, 220), lambda: big(img, t, wt(7, 13) - .1, "+ FLASHES", 850, 190, CYAN)]

def s_roll(t, arr, img, t0):
    v = t - t0; e = ease((t - wt(8, 5)) / .9); s = 640; water(arr, t); barreleye(arr, 540 + .45 * s, 1020, s, t, 0, eye=e, glow=.5)
    return [lambda: big(img, t, wt(8, 5) - .1, "EYES ROLL", 300, 240, AMBER), lambda: big(img, t, wt(8, 7) - .1, "FORWARD", 500, 220), lambda: REC(img, t)]

def s_strike(t, arr, img, t0):
    v = t - t0; p = ease(v / 1.2); water(arr, t, (4, 18, 30)); jelly(arr, 330, 420 + 200 * p, 70, t, .9, flash=p * .7)
    barreleye(arr, 640 - 150 * p, 1150 - 450 * p, 420, t * 2, .95 * p, eye=1, glow=.6)
    return [lambda: big(img, t, wt(9, 2) - .1, "TILTS UP", 1650, 160), lambda: big(img, t, wt(9, 5) - .1, "STRIKE", 300, 290, RED)]

def s_q(t, arr, img, t0):
    v = t - t0; a = np.zeros_like(arr); water(a, t, (2, 12, 22)); b = a.copy()
    barreleye(a, 330, 850, 220, t, .05, glow=.8); barreleye(b, 540 + .83 * 700, 900, 700, t, 0, nost=1)
    xx_ = np.arange(W)[None, :]; sp = 540 + 10 * math.sin(v * 3)
    arr[:] = np.where((xx_ < sp)[..., None], a, b); add(arr, lambda d, s: d.line([(sp * s, 0), (sp * s, H * s)], fill=(255, 255, 255), width=max(1, int(8 * s))), 18)
    return [lambda: big(img, t, wt(10, 1) - .1, "CUTE", 1480, 220, CYAN, x=270, mx=480), lambda: big(img, t, wt(10, 3) - .1, "CREEPY", 1480, 200, RED, x=810, mx=480), lambda: big(img, t, wt(10, 4) - .08, "COMMENT ONE WORD", 300, 150), lambda: REC(img, t)]

def s_shield(t, arr, img, t0):
    v = t - t0; water(arr, t, (6, 18, 30)); siph(arr, t); barreleye(arr, 560 - 30 * v, 960, 330, t, -.05, glow=.4)
    return [lambda: big(img, t, wt(11, 5) - .1, "A SHIELD?", 1480, 220, AMBER), lambda: tg(img, t, t0 + .2, "ONE IDEA FROM SCIENTISTS · RECREATION", 1660)]

def s_follow(t, arr, img, t0):
    c = [t0, wt(12, 6) - .08, wt(12, 11) - .08]; j, v = shots(t, c)
    if j == 0: water(arr, t); barreleye(arr, 560 + 40 * v, 830, 330, t, .1, glow=.3); return [lambda: big(img, t, t0 + .1, "ONE REAL FIND", 300, 200)]
    if j == 1: water(arr, t, (4, 16, 30)); barreleye(arr, 700 - 80 * v, 830, 260, t * 1.3, -.15); return [lambda: big(img, t, c[1], "EVERY DAY", 300, 270, AMBER)]
    water(arr, t); barreleye(arr, 590, 830, 380 - 30 * v, t, 0, glow=.4); return [lambda: big(img, t, c[2], "FOLLOW", 300, 330, AMBER), lambda: REC(img, t)]

def s_1939(t, arr, img, t0):
    c = [t0, wt(13, 5) - .06]; j, v = shots(t, c)
    if j == 0:
        water(arr, t, (3, 12, 22)); barreleye(arr, 560, 830, 400 + 40 * v, t, 0, glow=.6)
        return [lambda: big(img, t, wt(13, 3) - .1, "STRANGEST PART", 300, 190, AMBER)]
    arr[:] = grad((150, 130, 100), (70, 55, 40), .7); barreleye(arr, 560, 850, 380, 0, 0, dome=0, sepia=True)
    arr[:] = arr * (.95 + .05 * np.random.default_rng(int(t * 12)).random((H // 8, W // 8)).repeat(8, 0).repeat(8, 1)[..., None])
    return [lambda: big(img, t, wt(13, 9) - .1, "1939", 330, 300, WHITE), lambda: tg(img, t, c[1] + .1, "FIRST DESCRIBED BY SCIENTISTS · NO DOME", 1660, (250, 235, 210))]

def s_loop(t, arr, img, t0):
    if t < TOTAL - LOOPCUT:
        c = [t0, wt(14, 4) - .06, wt(14, 9) - .06]; j, v = shots(t, c)
        if j == 0:
            water(arr, t, (3, 12, 22)); barreleye(arr, 560, 830, 360, t, 0, glow=.3)
            return [lambda: big(img, t, wt(14, 2) - .1, "70 YEARS", 300, 270, AMBER)]
        if j == 1:
            water(arr, t, (6, 20, 30)); barreleye(arr, 560 + 20 * v, 830 - 30 * v, 360, t, .1 * v, dome=max(0, 1 - ease(v / 1.0)), k=.95); net(arr, v, .8)
            return [lambda: big(img, t, wt(14, 6) - .1, "NETS DESTROYED IT", 320, 170, RED), lambda: REC(img, t)]
        water(arr, t, (3, 12, 22)); barreleye(arr, 590, 830, 380 + 25 * v, t, .05, k=.6 + .4 * ease(v / 1.5))
        return [lambda: big(img, t, c[2], "NOBODY KNEW…", 300, 220), lambda: endtext(img, t)]
    o = s_hook(t, arr, img, 0, t - TOTAL); return o[:3] + [lambda: endtext(img, t)]

SC = build([s_hook, s_dots, s_rov, s_name, s_nost, s_dome, s_up, s_hunt, s_roll, s_strike, s_q, s_shield, s_follow, s_1939, s_loop], None)
IMPACTS = [wt(0, 4), wt(1, 7), wt(2, 6), wt(4, 3), wt(5, 1), wt(6, 2), wt(6, 6), wt(8, 7), wt(9, 5), wt(10, 1), wt(10, 3), wt(13, 9), wt(14, 4)]
