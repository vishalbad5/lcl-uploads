HL = set("perfect purple ball deep seafloor california scientists live no idea egg animal experts stumped robot unfolded two lobes not sea slug never named".split())
REDW = {"stumped", "unfolded", "not"}
PURP = (150, 70, 200)
_r = np.random.default_rng(58)
_n1 = cv2.GaussianBlur(_r.standard_normal((H, W)).astype(np.float32), (0, 0), 3)
_n2 = cv2.GaussianBlur(_r.standard_normal((H, W)).astype(np.float32), (0, 0), 18)
FT = (0.5 * _n1 / (_n1.std() + 1e-6) + 0.8 * _n2 / (_n2.std() + 1e-6))
yy0, xx0 = np.mgrid[0:H, 0:W].astype(np.float32)

def deep(arr, t, a=(2, 10, 22), b=(0, 2, 6)): arr[:] = grad(a, b, .8); snow(arr, t, .03, bright=.45)

def floor(arr, t, hy=1000, px=540, py=1150, pr=650, sx=0.0, k=1.0):
    """seafloor below horizon hy with a lamp pool at (px,py)"""
    sh = int(sx) % W
    tex = np.roll(FT, sh, axis=1)
    d = np.clip((yy0 - hy) / (H - hy), 0, 1)
    base = np.array([60, 55, 48], np.float32)[None, None] * (0.35 + 0.65 * d[..., None])
    base = base * (1 + 0.22 * tex[..., None])
    pool = np.exp(-(((xx0 - px) / pr) ** 2 + ((yy0 - py) / (pr * .55)) ** 2))
    base = base * (0.25 + 1.3 * pool[..., None])
    m = (yy0 > hy)[..., None] * np.clip((yy0 - hy) / 60, 0, 1)[..., None] * k
    arr[:] = arr * (1 - m) + base * m

def blob(arr, cx, cy, rx, ry, col=PURP, t=0, k=1.0, ang=0.0, dots=1.0):
    x0, x1 = int(max(0, cx - max(rx, ry) - 4)), int(min(W, cx + max(rx, ry) + 4))
    y0, y1 = int(max(0, cy - max(rx, ry) - 4)), int(min(H, cy + max(rx, ry) + 4))
    if x1 <= x0 or y1 <= y0: return
    X = xx0[y0:y1, x0:x1] - cx; Y = yy0[y0:y1, x0:x1] - cy
    ca, sa = math.cos(ang), math.sin(ang)
    u = (X * ca + Y * sa) / rx; v = (-X * sa + Y * ca) / ry
    r2 = u * u + v * v; nz = np.sqrt(np.clip(1 - r2, 0, 1))
    L = np.array([-.45, -.6, .66]); L /= np.linalg.norm(L)
    dif = np.clip(u * L[0] + v * L[1] + nz * L[2], 0, 1)
    rz = 2 * dif * nz - L[2]; spec = np.clip(rz, 0, 1) ** 28
    bump = np.clip(np.sin(u * 23 + 1.3) * np.sin(v * 21 + .7) * np.sin((u + v) * 17), 0, 1) ** 6 * dots
    rim = np.clip(1 - nz, 0, 1) ** 3
    c = np.array(col, np.float32)
    out = c * (0.18 + 0.95 * dif)[..., None] + (255 * 0.9 * spec)[..., None] + (bump * 150 * (0.4 + dif))[..., None] + np.array([90, 60, 160]) * (rim * .5)[..., None]
    a = (np.clip((1 - r2) * min(rx, ry) / 3, 0, 1) * k)[..., None]
    sub = arr[y0:y1, x0:x1]; arr[y0:y1, x0:x1] = sub * (1 - a) + out * a

def shadow(arr, cx, cy, rx, k=.6):
    m = np.exp(-(((xx0 - cx) / rx) ** 2 + ((yy0 - cy) / (rx * .22)) ** 2)) * k
    arr[:] = arr * (1 - m[..., None])

def orb(arr, cx, cy, r, t, k=1.0, p=0.0):
    """p=0 ball, p=1 unfolded into two lobes"""
    shadow(arr, cx + .2 * r, cy + r * .95, r * (1.1 + .4 * p), .7 * k)
    if p <= 0.001:
        blob(arr, cx, cy, r, r, t=t, k=k); return
    q = ease(p); s = r * (0.72 + .1 * q)
    for sgn in (-1, 1):
        blob(arr, cx + sgn * q * r * .62, cy + q * r * .25, s * (1 + .25 * q), s * (1 - .3 * q), t=t, k=k, ang=sgn * .35 * q)

def slug(arr, cx, cy, sc, t, k=1.0):
    shadow(arr, cx, cy + 120 * sc, 330 * sc, .6 * k)
    wv = 6 * sc * math.sin(t * 2)
    blob(arr, cx, cy, 300 * sc, 150 * sc + wv, (135, 60, 185), t, k, 0.0, .6)
    blob(arr, cx - 200 * sc, cy - 60 * sc, 110 * sc, 85 * sc, (150, 75, 200), t, k, 0.2, .4)
    for dx in (-1, 1):
        x = cx - 250 * sc + dx * 30 * sc
        over(arr, lambda d, x=x, dx=dx: d.line([(x, cy - 110 * sc), (x - 30 * sc + dx * 25 * sc, cy - 230 * sc + 8 * math.sin(t * 3 + dx))], fill=(170, 100, 215, int(255 * k)), width=max(2, int(22 * sc))))

def rov(arr, x, y, s0=1.0, hose=None):
    if hose: over(arr, lambda d: d.line([(x - 40 * s0, y + 60 * s0), hose], fill=(220, 220, 210, 255), width=max(2, int(22 * s0))))
    over(arr, lambda d: (d.rectangle((x - 140 * s0, y - 90 * s0, x + 140 * s0, y + 80 * s0), fill=(215, 175, 40, 255)), d.rectangle((x - 140 * s0, y + 50 * s0, x + 140 * s0, y + 80 * s0), fill=(55, 55, 55, 255))))
    for ox in (-90, 90):
        add(arr, lambda d, s, ox=ox: d.ellipse(((x + ox * s0 - 30 * s0) * s, (y + 40 * s0) * s, (x + ox * s0 + 30 * s0) * s, (y + 100 * s0) * s), fill=(255, 250, 225)), 26, .9)

def LIVE(img, t):
    if (t * 2) % 2 < 1.4: ImageDraw.Draw(img).ellipse((70, 132, 100, 162), fill=(255, 50, 50, 255))
    tg(img, t, -1, "LIVE", 128, WHITE, 112, 34)

def s_hook(t, arr, img, t0, u=None):
    u = t if u is None else u
    deep(arr, u); floor(arr, u, 900, 540 + 10 * u, 1000, 700, 14 * u)
    orb(arr, 540 - 6 * u, 760, 250 + 4 * u, u)
    return [lambda: big(img, t, -1, "PURPLE ORB", 210, 190, (205, 150, 255)), lambda: tg(img, t, -1, "E/V NAUTILUS · OFF CALIFORNIA · 2016", 1560, CYAN, 70, 34), lambda: REC(img, t)]

def s_live(t, arr, img, t0):
    c = [t0, wt(1, 4) - .06]; j, v = shots(t, c)
    if j == 0:
        arr[:] = grad((14, 16, 22), (4, 4, 8), 1)
        sub = np.zeros_like(arr); deep(sub, t); floor(sub, t, 900, 540, 1000, 700, 20 * t); orb(sub, 560, 760, 210, t)
        sm = cv2.resize(sub, (820, 1458)); x0, y0 = 130, 200 + int(10 * v)
        arr[y0:y0 + 1458, x0:x0 + 820] = sm * .95
        over(arr, lambda d: d.rectangle((x0 - 14, y0 - 14, x0 + 834, y0 + 1472), outline=(70, 70, 75, 255), width=14))
        return [lambda: LIVE(img, t), lambda: tg(img, t, t0 + .15, "SCIENTISTS WATCHING THE ROBOT'S CAMERA", 1690, (220, 220, 210), 540, 32, True)]
    deep(arr, t); floor(arr, t, 950, 540, 1100, 600, -30 * t)
    orb(arr, 540, 820, 150 + 20 * v, t)
    return [lambda: big(img, t, -1, '"I\'M STUMPED"', 300, 150, WHITE), lambda: tg(img, t, -1, "REAL QUOTE FROM THE SHIP'S LIVE STREAM", 420, (200, 200, 190), 540, 30, True), lambda: tg(img, t, -1, "ABOUT 4 CM ACROSS", 1560, CYAN, 70, 34)]

def s_egg(t, arr, img, t0):
    c = [t0, wt(2, 2) - .06, wt(2, 5) - .06]; j, v = shots(t, c)
    deep(arr, t); floor(arr, t, 1000 - 40 * j, 540, 1150, 650, 40 * t + 300 * j)
    if j == 0:
        orb(arr, 540 + 20 * v, 760, 300 + 30 * v, t)
        return [lambda: big(img, t, -1, "AN EGG?", 260, 200, AMBER)]
    if j == 1:
        orb(arr, 380, 820, 140, t); orb(arr, 760, 700, 90 + 0 * v, t, .8)
        return [lambda: big(img, t, -1, "NEW ANIMAL?", 260, 190, AMBER)]
    orb(arr, 540, 760, 220 - 20 * v, t)
    return [lambda: big(img, t, wt(2, 9) - .1, "STUMPED", 280, 230, RED), lambda: REC(img, t)]

def s_unfold(t, arr, img, t0):
    c = [t0, wt(3, 6) - .06]; j, v = shots(t, c)
    deep(arr, t)
    if j == 0:
        floor(arr, t, 1000, 540, 1100, 650, 25 * t)
        orb(arr, 560, 900, 120, t)
        y = -200 + 520 * ease(v / 1.2)
        rov(arr, 470, y, 1.1, (560, 900 - 100 * ease((v - 1) / .4)))
        return [lambda: big(img, t, -1, "PULLED IN", 250, 170, AMBER), lambda: REC(img, t)]
    floor(arr, t, 1050, 540, 1150, 650, -20 * t)
    p = ease((t - wt(3, 8)) / .6)
    orb(arr, 540, 760, 230, t, 1, p)
    fl = max(0, 1 - (t - wt(3, 9)) / .25) if t > wt(3, 9) else 0; arr[:] = arr + fl * 110
    return [lambda: big(img, t, wt(3, 9) - .1, "IT UNFOLDED", 260, 190, RED)]

def s_lobes(t, arr, img, t0):
    v = t - t0; deep(arr, t); floor(arr, t, 1050, 540, 1150, 650, 30 * t)
    orb(arr, 540 - 10 * v, 760, 260 + 15 * v, t, 1, 1)
    return [lambda: big(img, t, -1, "2 LOBES", 230, 210, AMBER), lambda: big(img, t, wt(4, 2) - .1, "NOT AN EGG", 420, 140, RED),
            lambda: tg(img, t, t0 + .1, "TOUCH IT OR RUN? COMMENT ONE WORD", 1560, WHITE, 540, 40, True)]

def s_end(t, arr, img, t0):
    if t < TOTAL - LOOPCUT:
        v = t - t0; p = ease((t - wt(5, 11)) / 0.9); u = t - TOTAL
        deep(arr, t); floor(arr, t, 950, 540, 1050, 680, 20 * t)
        if p <= 0:
            slug(arr, 540 + 20 * v, 780, 1.1, t)
        else:
            slug(arr, 540 + 20 * v, 780, 1.1 * (1 - p) + .3 * p, t, 1 - p)
            orb(arr, 540 - 6 * u, 760, (250 + 4 * u) * p + 60 * (1 - p), u, p)
        return [lambda: big(img, t, wt(5, 4) - .1, "A SEA SLUG", 250, 200, AMBER, t1=wt(5, 11)), lambda: big(img, t, wt(5, 9) - .1, "NEVER NAMED?", 1500, 130, WHITE, t1=wt(5, 11)), lambda: endtext(img, t)]
    o = s_hook(t, arr, img, 0, t - TOTAL); return o[:1] + [lambda: endtext(img, t)]

SC = build([s_hook, s_live, s_egg, s_unfold, s_lobes, s_end], None)
IMPACTS = [wt(0, 3), wt(1, 5), wt(2, 9), wt(3, 9), wt(4, 2), wt(5, 5), wt(5, 11)]
