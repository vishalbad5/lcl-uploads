HL = set("headless chicken monster 3 kilometres antarctica head gut body sea cucumber swims cloak touch skin lights glowing cloud burglar alarm hunters grows back genius luck comment word 2018 cameras fishing lines gulf mexico real strange every day follow swimming".split())
REDW = {"monster", "peels", "grabbed"}
CY_ = (80, 200, 255); PINK = (225, 70, 100)
# ---------- swimming sea cucumber (Enypniastes eximia), drawn in code ----------
def _tf(cx, cy, s, ang):
    ca, sa = math.cos(ang), math.sin(ang)
    return lambda x, y: (cx + s * (x * ca - y * sa), cy + s * (x * sa + y * ca))
def _body(T, t, n=60):
    out = []
    for th in np.linspace(0, 2 * math.pi, n, endpoint=False):
        r = 1 + .05 * math.sin(3 * th + 2.1 * t) + .03 * math.sin(5 * th - 1.3 * t)
        x = math.cos(th) * r; y = .56 * math.sin(th) * r * (1 + .22 * math.cos(th))
        out.append(T(x, y))
    return out
def _veil(T, t, flap):
    bx, by = -.55, -.35; out = [T(-.95, -.05), T(-.85, -.3)]; ribs = []
    for a in np.linspace(math.radians(190), math.radians(300), 9):
        a2 = a + flap * .35 * math.sin(a * 3) ; r = 1.05 + .08 * math.sin(4 * a + t * 3)
        p = T(bx + r * math.cos(a2), by + r * .85 * math.sin(a2)); out.append(p); ribs.append((T(bx, by), p))
    out += [T(-.15, -.55), T(-.4, -.45)]
    return out, ribs
def _tail(T, t, flap):
    out = [T(.85, -.18)]
    for a in np.linspace(-.9, .9, 7): out.append(T(.95 + .45 * math.cos(a + .25 * flap), .55 * math.sin(a + .25 * flap)))
    out.append(T(.85, .2)); return out
def _gut(T, t):
    pts = []
    for u in np.linspace(0, 1, 70):
        ph = 11 * math.pi * u + .6 * t
        pts.append(T(-.6 + 1.2 * u + .06 * math.cos(ph), .08 + .07 * math.sin(ph) * (1 - .3 * u) + .12 * math.sin(2.2 * math.pi * u + .4)))
    return pts
def creature(arr, cx, cy, s, t, ang=0.0, flap=None, glow=0.0, skin=1.0, k=1.0):
    if flap is None: flap = math.sin(t * 2.4)
    T = _tf(cx, cy, s, ang); B = _body(T, t); V, ribs = _veil(T, t, flap); TL = _tail(T, t, -flap)
    S = lambda pts, sc: [(x * sc, y * sc) for x, y in pts]
    sk = skin * k
    # light pool from the camera
    add(arr, lambda d, sc: d.ellipse(((cx - 1.9 * s) * sc, (cy - 1.3 * s) * sc, (cx + 1.9 * s) * sc, (cy + 1.3 * s) * sc), fill=(14, 34, 48)), 60, k)
    # membranes (veil + tail) translucent
    def mem(d):
        d.polygon(V, fill=(215, 75, 110, int(75 * sk))); d.polygon(TL, fill=(200, 60, 95, int(70 * sk)))
        for a, b in ribs: d.line([a, b], fill=(150, 25, 55, int(130 * sk)), width=max(2, int(s * .018)))
    over(arr, mem)
    add(arr, lambda d, sc: [d.line([(a[0] * sc, a[1] * sc), (b[0] * sc, b[1] * sc)], fill=(255, 120, 150), width=max(1, int(s * .012 * sc))) for a, b in ribs], 3, .35 * sk)
    # body
    over(arr, lambda d: d.polygon(B, fill=(170, 30, 60, int(105 * sk))))
    add(arr, lambda d, sc: d.polygon(S(B, sc), fill=(255, 110, 140)), s * .3, .42 * sk)
    hx, hy = T(-.1, -.36); add(arr, lambda d, sc: d.ellipse(((hx - .42 * s) * sc, (hy - .07 * s) * sc, (hx + .42 * s) * sc, (hy + .07 * s) * sc), fill=(255, 200, 215)), s * .08, .35 * sk)
    # gut (pale mud inside)
    g = _gut(T, t); over(arr, lambda d: d.line(g, fill=(205, 165, 120, int(150 * k)), width=max(3, int(s * .045)), joint="curve"))
    add(arr, lambda d, sc: d.line(S(g, sc), fill=(255, 215, 160), width=max(1, int(s * .02 * sc))), 5, .25 * k)
    # rim light + tentacles at the mouth
    add(arr, lambda d, sc: d.line(S(B + B[:1], sc), fill=(255, 150, 170), width=max(1, int(s * .02 * sc))), 4, .55 * sk)
    def tent(d, sc):
        for i in range(8):
            a0 = math.radians(150 + 14 * i); x0, y0 = -.98 + .1 * math.cos(a0), .08 + .14 * math.sin(a0) * .6
            pts = [T(x0 - .05 * j - .03 * j * math.cos(a0), y0 + .04 * j * math.sin(t * 3 + i + j) + .03 * j) for j in range(5)]
            d.line(S(pts, sc), fill=(255, 140, 150), width=max(1, int(s * .02 * sc)))
    add(arr, tent, 2, .7 * k)
    if glow > 0:
        add(arr, lambda d, sc: d.polygon(S(B, sc), fill=CY_), s * .35, glow * 1.1)
        add(arr, lambda d, sc: d.polygon(S(V, sc), fill=CY_), s * .2, glow * .6)
        rr = np.random.default_rng(int(t * 30) % 7)
        def sp(d, sc):
            for _ in range(90):
                x, y = rr.uniform(-1, 1), rr.uniform(-.5, .5)
                if x * x + (y / .56) ** 2 < 1:
                    X, Y = T(x, y); q = rr.uniform(2, 6); d.ellipse(((X - q) * sc, (Y - q) * sc, (X + q) * sc, (Y + q) * sc), fill=(200, 250, 255))
        add(arr, sp, 3, glow)
_PR = np.random.default_rng(5); PEEL = [(_PR.uniform(0, 2 * math.pi), _PR.uniform(.85, 1.1), _PR.uniform(.3, 1.6), _PR.uniform(2, 7)) for _ in range(260)]
def peel(arr, cx, cy, s, p, k=1.0, t=0):
    def f(d, sc):
        for th, r0, sp_, q in PEEL:
            r = r0 + sp_ * p; x = cx + s * r * math.cos(th) + 30 * math.sin(t * 2 + th * 5) * p; y = cy + s * .6 * r * math.sin(th) - 60 * p * sp_
            d.ellipse(((x - q) * sc, (y - q) * sc, (x + q) * sc, (y + q) * sc), fill=(150, 235, 255))
    add(arr, f, 5, k * max(0, 1 - .45 * p)); add(arr, f, 30, .6 * k * max(0, 1 - .45 * p))
def fish(arr, x, y, s, dirn=1, k=1.0, specks=0.0, t=0):
    pts = [(x + dirn * s * a, y + s * b) for a, b in [(-1, 0), (-.6, -.32), (.2, -.36), (.7, -.12), (1.15, -.4), (1.05, 0), (1.15, .4), (.7, .12), (.2, .34), (-.6, .3)]]
    add(arr, lambda d, sc: d.ellipse(((x - 2.2 * s) * sc, (y - 1.2 * s) * sc, (x + 2.2 * s) * sc, (y + 1.2 * s) * sc), fill=(20, 45, 60)), 50, k)
    over(arr, lambda d: d.polygon(pts, fill=(70, 84, 96, int(255 * k))))
    add(arr, lambda d, sc: d.line([(a * sc, b * sc) for a, b in pts[:5]], fill=(170, 200, 215), width=max(1, int(5 * sc))), 3, .9 * k)
    add(arr, lambda d, sc: d.ellipse(((x - dirn * s * .62 - 6) * sc, (y - s * .1 - 6) * sc, (x - dirn * s * .62 + 6) * sc, (y - s * .1 + 6) * sc), fill=(200, 210, 200)), 0, k)
    if specks > 0:
        rr = np.random.default_rng(9)
        def f(d, sc):
            for _ in range(60):
                a, b = rr.uniform(-1, 1.1), rr.uniform(-.35, .35); X, Y = x + dirn * s * a, y + s * b + 6 * math.sin(t * 5 + a * 9); q = rr.uniform(3, 7)
                d.ellipse(((X - q) * sc, (Y - q) * sc, (X + q) * sc, (Y + q) * sc), fill=(150, 235, 255))
        add(arr, f, 4, specks); add(arr, f, 26, .5 * specks)
def shark(arr, x, y, s, k=1.0):
    pts = [(x + s * a, y + s * b) for a, b in [(-1, 0), (-.7, -.2), (-.1, -.26), (.1, -.62), (.3, -.24), (.8, -.1), (1.3, -.45), (1.2, 0), (1.3, .35), (.8, .1), (.2, .24), (-.1, .4), (-.2, .22), (-.7, .18)]]
    over(arr, lambda d: d.polygon(pts, fill=(30, 40, 50, int(240 * k))))
    add(arr, lambda d, sc: d.line([(a * sc, b * sc) for a, b in pts[:7]], fill=(120, 160, 180), width=max(1, int(7 * sc))), 6, .9 * k)
def water(arr, t, a=(5, 22, 36), b=(0, 3, 8)): arr[:] = grad(a, b, .8); snow(arr, t, .04, bright=.6)
def hud(img, t, label="CAM 3"):
    d = ImageDraw.Draw(img); f = font(FONT_SMB, 34)
    for x0, y0, dx, dy in [(60, 140, 1, 1), (1020, 140, -1, 1), (60, 1500, 1, -1), (1020, 1500, -1, -1)]:
        d.line([(x0, y0 + 70 * dy), (x0, y0), (x0 + 70 * dx, y0)], fill=(230, 230, 220, 220), width=5)
    if int(t * 2) % 2 == 0: d.ellipse((90, 175, 120, 205), fill=(255, 50, 50, 255))
    d.text((135, 170), "REC  " + label, font=f, fill=(240, 240, 230, 255), stroke_width=3, stroke_fill=(0, 0, 0, 200))

# ---------- scenes ----------
def s_hook(t, arr, img, t0, u=None):
    u = t if u is None else u
    water(arr, u); creature(arr, 560 - 12 * u, 830, 400 + 8 * u, u, -.12)
    return [lambda: big(img, t, -1, "HEADLESS CHICKEN", 240, 170), lambda: big(img, t, -1, "MONSTER?", 430, 230, AMBER), lambda: REC(img, t)]

def s_down(t, arr, img, t0):
    c = [t0, wt(1, 4) - .06]; j, v = shots(t, c)
    if j == 0:
        p = ease((t - t0) / 2.4); water(arr, t, (10, 40, 60), (0, 4, 10)); y = 300 + 900 * p
        add(arr, lambda d, s: d.line([(540 * s, 0), (540 * s, y * s)], fill=(160, 170, 170), width=max(1, int(4 * s))))
        over(arr, lambda d: d.rounded_rectangle((470, y, 610, y + 120), 14, fill=(200, 160, 40, 255)))
        add(arr, lambda d, s: d.polygon([(540 * s, (y + 120) * s), (330 * s, (y + 700) * s), (750 * s, (y + 700) * s)], fill=(60, 120, 150)), 40, .45)
        return [lambda: big(img, t, t0 + .05, f"{int(round(3000 * p, -1)):,} M", 330, 230, AMBER), lambda: big(img, t, wt(1, 2) - .1, "DOWN", 560, 170), lambda: tg(img, t, t0 + .2, "CAMERA ON A LINE · RECREATION", 1660)]
    arr[:] = grad((150, 190, 210), (4, 20, 34), .35); snow(arr, t, .04, bright=.5)
    over(arr, lambda d: d.polygon([(0, 0), (1080, 0), (1080, 360), (820, 400), (600, 330), (300, 390), (0, 340)], fill=(235, 242, 248, 255)))
    over(arr, lambda d: d.polygon([(0, 340), (300, 390), (600, 330), (820, 400), (1080, 360), (1080, 470), (0, 470)], fill=(120, 170, 200, 200)))
    creature(arr, 540 + 30 * v, 1050, 150, t, -.1, k=.9)
    return [lambda: big(img, t, c[1], "ANTARCTICA", 620, 200, AMBER), lambda: tg(img, t, c[1] + .1, "SOUTHERN OCEAN, ~3 KM DOWN · RECREATION", 1660)]

def s_gut(t, arr, img, t0):
    c = [t0, wt(2, 3) - .06]; j, v = shots(t, c)
    if j == 0:
        water(arr, t); creature(arr, 540 + 15 * v, 820, 380, t, .05)
        return [lambda: big(img, t, t0 + .05, "NO HEAD", 300, 260), lambda: REC(img, t)]
    water(arr, t); s = 520 + 30 * v; creature(arr, 560, 820, s, t, -.05)
    r = 1.5 - .5 * ease(v / .35); add(arr, lambda d, sc: d.ellipse(((560 - .8 * s * r) * sc, (820 - .3 * s * r) * sc, (560 + .8 * s * r) * sc, (820 + .3 * s * r) * sc), outline=ORG, width=max(1, int(8 * sc))), 0, .9)
    return [lambda: big(img, t, c[1], "SEE-THROUGH", 260, 230, AMBER), lambda: tg(img, t, c[1] + .2, "ITS GUT, FULL OF SEAFLOOR MUD · RECREATION", 1660)]

def s_swim(t, arr, img, t0):
    c = [t0, wt(3, 5) - .06]; j, v = shots(t, c)
    if j == 0:
        water(arr, t, (4, 18, 30)); creature(arr, 880 - 160 * v, 900 - 20 * v, 210, t, -.15)
        return [lambda: big(img, t, t0 + .05, "A SEA CUCUMBER", 320, 190), lambda: REC(img, t)]
    water(arr, t, (6, 26, 40)); creature(arr, 600 - 70 * v, 840 - 40 * math.sin(v * 2.5), 330, t * 1.6, -.2 + .08 * math.sin(v * 3), flap=1.3 * math.sin(t * 3.6))
    return [lambda: big(img, t, c[1], "THAT SWIMS", 300, 250, AMBER), lambda: tg(img, t, c[1] + .15, "WAVING A WEBBED CLOAK · RECREATION", 1660)]

def s_glow(t, arr, img, t0):
    c = [t0, wt(4, 6) - .06, wt(4, 9) - .06]; j, v = shots(t, c); cx, cy, s = 540, 860, 330
    if j == 0:
        water(arr, t); creature(arr, cx, cy, s, t, -.05)
        p = ease((t - t0) / max(.3, c[1] - t0 - .2)); fish(arr, 1250 - 450 * p, 700 + 60 * p, 130, 1)
        return [lambda: big(img, t, wt(4, 1) - .1, "TOUCH IT", 290, 250), lambda: REC(img, t)]
    if j == 1:
        water(arr, t, (2, 10, 20)); creature(arr, cx, cy, s, t, -.05, glow=.4 + .6 * ease(v / .25)); fish(arr, 800 + 200 * v, 700, 130, 1, specks=.6)
        return [lambda: big(img, t, c[1], "IT GLOWS", 290, 270, CYAN), lambda: tg(img, t, c[1] + .1, "BIOLUMINESCENCE · RECREATION", 1660)]
    water(arr, t, (2, 10, 20)); p = v / max(.5, ps(5) - c[2]); creature(arr, cx, cy, s, t, -.05, glow=max(0, .7 - p), skin=1 - .6 * ease(p * 1.5))
    peel(arr, cx, cy, s, 1.1 * ease(p), 1.0, t); fish(arr, 950 + 300 * p, 650 - 80 * p, 120, 1, specks=1.0, t=t)
    return [lambda: big(img, t, c[2], "SKIN PEELS OFF", 290, 220, RED), lambda: tg(img, t, c[2] + .1, "A GLOWING CLOUD · RECREATION", 1660)]

def s_alarm(t, arr, img, t0):
    c = [t0, wt(5, 8) - .06]; j, v = shots(t, c)
    water(arr, t, (2, 12, 22)); p = (t - t0) / (ps(6) - t0)
    fish(arr, 360 - 100 * p, 820 + 30 * math.sin(t * 2), 190, -1, specks=1.0, t=t)
    if j == 1: shark(arr, 1450 - 600 * ease(v / 2.2), 860, 420, .4 + .6 * ease(v / .6))
    out = [lambda: big(img, t, wt(5, 6) - .1, "BURGLAR ALARM?", 300, 220, AMBER), lambda: tg(img, t, t0 + .2, "ONE IDEA FROM SCIENTISTS · RECREATION", 1660)]
    if j == 1: out.append(lambda: big(img, t, c[1], "CALLING BIGGER HUNTERS", 480, 130))
    return out

def s_regrow(t, arr, img, t0):
    v = t - t0; p = ease(v / 1.6); water(arr, t); creature(arr, 540, 840, 360 + 20 * v, t, -.08, glow=.25 * (1 - p), skin=.35 + .65 * p)
    return [lambda: big(img, t, wt(6, 2) - .1, "GROWS IT BACK", 300, 230, AMBER), lambda: REC(img, t)]

def s_q(t, arr, img, t0):
    v = t - t0; c1 = wt(7, 3) - .08; a = np.zeros_like(arr); water(a, t, (2, 12, 22)); b = a.copy()
    creature(a, 300, 900, 230, t, -.1, glow=.8); creature(b, 800, 900, 230, t + 1, .1)
    sp = 540 + 10 * math.sin(v * 3); arr[:] = np.where((xx < sp)[..., None], a, b); add(arr, lambda d, s: d.line([(sp * s, 0), (sp * s, H * s)], fill=(255, 255, 255), width=max(1, int(8 * s))), 18)
    return [lambda: big(img, t, t0 + .05, "GENIUS", 560, 190, CYAN, x=270, mx=480), lambda: big(img, t, wt(7, 2) - .1, "LUCK", 560, 220, AMBER, x=810, mx=480), lambda: big(img, t, c1, "COMMENT ONE WORD", 280, 150), lambda: REC(img, t)]

def s_2018(t, arr, img, t0):
    c = [t0, wt(8, 6) - .06, wt(8, 12) - .06]; j, v = shots(t, c)
    if j == 0:
        water(arr, t, (10, 30, 30), (2, 6, 6)); creature(arr, 560 - 20 * v, 830, 300, t, -.1)
        arr[:] = arr * .9 + np.random.default_rng(int(t * 30)).normal(0, 6, (H // 4, W // 4)).repeat(4, 0).repeat(4, 1)[..., None]
        return [lambda: hud(img, t, "AUSTRALIAN ANTARCTIC DIVISION"), lambda: big(img, t, t0 + .05, "2018", 330, 260, AMBER), lambda: tg(img, t, -1, "RECREATION OF THE FOOTAGE", 1660)]
    if j == 1:
        water(arr, t, (8, 34, 50)); add(arr, lambda d, s: d.line([(0, 380 * s), (W * s, 300 * s)], fill=(170, 170, 160), width=max(1, int(4 * s))))
        for i, x in enumerate((220, 540, 860)):
            y = 330 + 80 * i * 0 + (380 - 300) * (1 - x / W) * 0 + 500 * ease((v - .2 * i) / 1.2)
            add(arr, lambda d, s, x=x, y=y: d.line([(x * s, (380 - 80 * x / W) * s), (x * s, y * s)], fill=(150, 150, 140), width=max(1, int(3 * s))))
            over(arr, lambda d, x=x, y=y: d.rounded_rectangle((x - 50, y, x + 50, y + 90), 12, fill=(210, 170, 50, 255)))
            add(arr, lambda d, s, x=x, y=y: d.polygon([(x * s, (y + 90) * s), ((x - 140) * s, (y + 520) * s), ((x + 140) * s, (y + 520) * s)], fill=(60, 120, 150)), 30, .35)
        return [lambda: big(img, t, c[1], "ON FISHING LINES", 230, 190), lambda: tg(img, t, c[1] + .1, "CAMERAS DROPPED OVER THE SIDE · RECREATION", 1660)]
    water(arr, t); creature(arr, 540, 900, 260, t, -.1, k=.55)
    return [lambda: big(img, t, c[2], "BEFORE THAT, ONLY", 280, 150), lambda: big(img, t, wt(8, 21) - .1, "GULF OF MEXICO", 470, 210, AMBER), lambda: REC(img, t)]

def s_follow(t, arr, img, t0):
    c = [t0, wt(9, 6) - .08, wt(9, 10) - .08]; j, v = shots(t, c)
    if j == 0: water(arr, t); creature(arr, 540 + 40 * v, 850, 300, t, .15, glow=.2); return [lambda: big(img, t, t0 + .1, "ONE REAL FIND", 300, 200)]
    if j == 1: water(arr, t, (4, 16, 30)); creature(arr, 620 - 60 * v, 880, 240, t * 1.3, -.25); return [lambda: big(img, t, c[1], "EVERY DAY", 300, 270, AMBER)]
    water(arr, t); creature(arr, 540, 850, 340 - 30 * v, t, 0); return [lambda: big(img, t, c[2], "FOLLOW", 300, 330, AMBER), lambda: REC(img, t)]

def s_loop(t, arr, img, t0):
    if t < TOTAL - LOOPCUT:
        v = t - t0; water(arr, t, (3, 12, 22)); creature(arr, 540 + 140 * v, 950 - 60 * v, 300 * (1 - .45 * ease(v / 2.5)), t, -.35, k=1 - .3 * ease(v / 2.5))
        return [lambda: big(img, t, wt(10, 4) - .1, "STILL DOWN THERE", 300, 200, AMBER), lambda: endtext(img, t)]
    o = s_hook(t, arr, img, 0, t - TOTAL); return o[:3] + [lambda: endtext(img, t)]

SC = build([s_hook, s_down, s_gut, s_swim, s_glow, s_alarm, s_regrow, s_q, s_2018, s_follow, s_loop], None)
IMPACTS = [wt(1, 5), wt(2, 1), wt(3, 3), wt(4, 1), wt(4, 6), wt(4, 13), wt(5, 7), wt(7, 0), wt(7, 2), wt(8, 21)]
